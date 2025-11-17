import pdfplumber
import re
import pandas as pd

def to_24h(time_str):
    """Convert 12-hour time string like '6:53 PM' to float hours (e.g., 18.883)."""
    h, m, mer = re.match(r"(\d{1,2}):(\d{2})\s*([AP]M)", time_str.strip(), re.I).groups()
    h, m = int(h), int(m)
    if mer.upper() == "PM" and h != 12:
        h += 12
    if mer.upper() == "AM" and h == 12:
        h = 0
    return h + m / 60.0

def to_12h(decimal_hour):
    """Convert float hour (e.g., 3.083) to 12-hour format (e.g., '3:05 AM')."""
    decimal_hour %= 24
    h = int(decimal_hour)
    m = int(round((decimal_hour - h) * 60))
    if m == 60:
        h = (h + 1) % 24
        m = 0
    mer = "AM" if h < 12 else "PM"
    h12 = h % 12 or 12
    return f"{h12}:{m:02d} {mer}"

def extract_full_prayers_with_tahajjud(pdf_path):
    """Extract all prayers and compute Tahajjud start from Maghrib–Sunrise."""
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join([p.extract_text() for p in pdf.pages if p.extract_text()])

    # Split per day (e.g. "October1st Wed" or "November1st Wed")
    # Match any month name followed by date and day abbreviation
    day_pattern = re.compile(r"((?:January|February|March|April|May|June|July|August|September|October|November|December)\s*\d{1,2}(?:st|nd|rd|th)?\s+\w{3})", re.I)
    chunks = day_pattern.split(text)

    results = []
    for i in range(1, len(chunks), 2):
        date_str = chunks[i].strip()
        body = chunks[i+1] if i + 1 < len(chunks) else ""

        def find(label):
            """Find time immediately following a prayer label."""
            m = re.search(rf"{label}\s*(\d{{1,2}}:\d{{2}}\s*[AP]M)", body, re.I)
            return m.group(1) if m else ""

        fajr = find("Fajr(?!.*Iqamah)") or find("Fajr")       # first Fajr
        fajr_iq = find("Fajr\\s*\\(Iqamah\\)")
        sunrise = find("Sunrise")
        zuhr = find("Zuhr(?!.*Iqamah)") or find("Zuhr")
        zuhr_iq = find("Zuhr\\s*\\(Iqamah\\)")
        asr = find("Asr(?!.*Iqamah)") or find("Asr")
        asr_iq = find("Asr\\s*\\(Iqamah\\)")
        maghrib = find("Maghrib(?!.*Iqamah)") or find("Maghrib")
        maghrib_iq = find("Maghrib\\s*\\(Iqamah\\)")
        isha = find("Isha(?!.*Iqamah)") or find("Isha")
        isha_iq = find("Isha\\s*\\(Iqamah\\)")

        # Skip incomplete rows
        if not (sunrise and maghrib):
            continue

        # Convert Sunrise & Maghrib for Tahajjud formula
        S = to_24h(sunrise)
        M = to_24h(maghrib)
        tahajjud = S - (24 - M + S) / 3
        if tahajjud < 0:
            tahajjud += 24

        # Convert full month name to abbreviation
        month_abbrev = {
            "January": "Jan", "February": "Feb", "March": "Mar", "April": "Apr",
            "May": "May", "June": "Jun", "July": "Jul", "August": "Aug",
            "September": "Sep", "October": "Oct", "November": "Nov", "December": "Dec"
        }
        date_abbrev = date_str
        for full, abbrev in month_abbrev.items():
            if full in date_str:
                date_abbrev = date_str.replace(full, abbrev)
                break
        
        results.append({
            "Date": date_abbrev,
            "Tahajjud (Last ⅓)": to_12h(tahajjud),
            "Fajr": fajr,
            "Fajr Iqamah": fajr_iq,
            "Sunrise": sunrise,
            "Zuhr": zuhr,
            "Zuhr Iqamah": zuhr_iq,
            "Asr": asr,
            "Asr Iqamah": asr_iq,
            "Maghrib": maghrib,
            "Maghrib Iqamah": maghrib_iq,
            "Isha": isha,
            "Isha Iqamah": isha_iq
        })

    df = pd.DataFrame(results)
    return df

# Example usage
pdf_path = "Nov prayer.pdf"  # Replace with your actual file
df = extract_full_prayers_with_tahajjud(pdf_path)
print(df)
df.to_csv("MCA_Prayers_with_Tahajjud.csv", index=False)
