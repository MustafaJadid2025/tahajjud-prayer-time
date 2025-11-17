# Tahajjud Prayer Time Calculator

This Python script extracts prayer times from PDF files and calculates the Tahajjud prayer time (last third of the night) for each day.

## Features

- Extracts prayer times (Fajr, Sunrise, Zuhr, Asr, Maghrib, Isha) and their Iqamah times from PDF files
- Calculates Tahajjud time using the formula: Sunrise - (24 - Maghrib + Sunrise) / 3
- Supports PDFs for any month (January through December)
- Exports results to CSV format

## Requirements

- Python 3.6 or higher
- Virtual environment (recommended)

## Setup Instructions

### 1. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 2. Activate the Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install pdfplumber pandas
```

## Usage

### Basic Usage

1. Place your PDF file in the project directory (e.g., `Nov prayer.pdf` or `Oct Prayer.pdf`)

2. Edit `Tahajud_calculator.py` and update the `pdf_path` variable on line 102:
   ```python
   pdf_path = "Nov prayer.pdf"  # Change to your PDF filename
   ```

3. Run the script:
   ```bash
   python3 Tahajud_calculator.py
   ```

4. The script will:
   - Extract prayer times from the PDF
   - Calculate Tahajjud times
   - Display the results in the terminal
   - Save the results to `MCA_Prayers_with_Tahajjud.csv`

### Example

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run the script
python3 Tahajud_calculator.py
```

**Output:**
- Console output showing the extracted data as a DataFrame
- CSV file: `MCA_Prayers_with_Tahajjud.csv` with all prayer times and calculated Tahajjud times

## Output Format

The CSV file contains the following columns:
- **Date**: Date in format "Month Day Abbr" (e.g., "Nov 1st Wed")
- **Tahajjud (Last ⅓)**: Calculated Tahajjud prayer time
- **Fajr**: Fajr prayer time
- **Fajr Iqamah**: Fajr Iqamah time
- **Sunrise**: Sunrise time
- **Zuhr**: Zuhr prayer time
- **Zuhr Iqamah**: Zuhr Iqamah time
- **Asr**: Asr prayer time
- **Asr Iqamah**: Asr Iqamah time
- **Maghrib**: Maghrib prayer time
- **Maghrib Iqamah**: Maghrib Iqamah time
- **Isha**: Isha prayer time
- **Isha Iqamah**: Isha Iqamah time

## Notes

- The script automatically detects the month name in the PDF (supports all 12 months)
- Days with incomplete prayer time data will be skipped
- The Tahajjud time is calculated based on the last third of the night between Maghrib and Sunrise

## Troubleshooting

**Empty DataFrame output:**
- Ensure your PDF contains prayer times in the expected format
- Check that the PDF has dates in format like "November 1st Wed" or "October 1st Wed"
- Verify that Sunrise and Maghrib times are present in the PDF

**Module not found error:**
- Make sure the virtual environment is activated
- Run `pip install -r requirements.txt` again

