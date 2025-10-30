# Data Automation Tool - Advanced Data Cleaner

**Automate your data cleaning workflow in seconds instead of hours.**

A professional-grade Python automation tool that cleans, validates, and enriches CSV/Excel data files. Built to handle enterprise-scale data tasks with advanced validation and bulk processing capabilities.

## 🚀 What It Does

### Core Cleaning Features
- ✅ **Removes duplicates** - Automatically detects and eliminates duplicate rows
- ✅ **Validates emails** - Checks email format and flags invalid addresses
- ✅ **Standardizes phone numbers** - Converts any format to `(XXX) XXX-XXXX`
- ✅ **Cleans whitespace** - Strips extra spaces and normalizes data
- ✅ **Removes empty rows** - Eliminates completely blank entries

### Advanced Features ⭐ NEW
- 🎯 **Excel Support** - Works with `.xlsx`, `.xls`, and `.csv` files
- 🚀 **Bulk Processing** - Process entire folders of files at once
- 📊 **Data Enrichment** - Extracts email domains, area codes, and data insights
- 🛡️ **Advanced Validation** - Detects fake/test data and suspicious patterns
- 💻 **GUI Interface** - User-friendly drag-and-drop interface for non-technical users
- 📈 **Detailed Reports** - Comprehensive statistics, errors, and warnings

## 📊 Real Results

**Manual Data Entry:** 1000 rows = ~4 hours of work  
**With This Tool:** 1000 rows = ~2 seconds

**Before:**
- Mixed email casing (JOHN@EMAIL.COM vs john@email.com)
- Inconsistent phone formats (555-1234, 5551234, (555) 123-4567)
- Duplicate entries
- Invalid data mixed in

**After:**
- Standardized formats across all fields
- Duplicates removed
- Invalid entries flagged in error report
- Clean, ready-to-use data

## ⚙️ Installation

```bash
# Clone or download this tool
cd data-automation-tool

# Install dependencies
pip install -r requirements.txt
```

## 🎯 Usage

### Command Line Interface

#### Single file (CSV or Excel):
```bash
python data_cleaner.py input.csv
python data_cleaner.py data.xlsx output.xlsx
```

#### Bulk processing multiple files:
```bash
# Process all CSV files in current directory
python data_cleaner.py --bulk *.csv cleaned/

# Process all Excel files in a folder
python data_cleaner.py --bulk data/*.xlsx output/
```

#### Example with sample data:
```bash
python data_cleaner.py sample_messy_data.csv
```

### Graphical User Interface (GUI) 🖱️

For non-technical users or visual workflow:

```bash
python data_cleaner_gui.py
```

**Features:**
- Drag-and-drop file selection
- Process single files, multiple files, or entire folders
- Custom output directory selection
- Real-time progress and logging
- No command line needed!

## 📋 Sample Output

```
==================================================
DATA CLEANING AUTOMATION TOOL
==================================================

✓ Loaded 15 rows from sample_messy_data.csv

Cleaning data...
✓ Removed 2 duplicate rows
✓ Removed 2 empty rows
✓ Cleaned 11 email addresses
✓ Standardized 11 phone numbers

Enriching data...
✓ Extracted 10 email domains
✓ Extracted 11 area codes
⚠ Generated 1 warnings (see report)

Saving results...
✓ Saved cleaned data to sample_messy_data_cleaned.csv
✓ Generated report: sample_messy_data_cleaned_report.txt

==================================================
DONE! Processed 15 rows
Final output: 11 rows
==================================================
```

## 📈 Use Cases

Perfect for:
- **Lead list cleaning** - Prepare contact lists for CRM import with domain extraction
- **E-commerce data** - Standardize customer information across platforms
- **Data migration** - Clean and validate data before moving between systems
- **Quality assurance** - Validate data entry work with advanced checks
- **Bulk processing** - Handle thousands of files and millions of records
- **Marketing campaigns** - Clean and enrich contact databases
- **Client deliverables** - Provide cleaned data files with professional reports

## 🛠️ Technical Details

**Built with:** Python 3.7+, Pandas, OpenPyXL, Tkinter  
**Input:** CSV (`.csv`) and Excel (`.xlsx`, `.xls`) files  
**Output:** Cleaned files + detailed reports with statistics and warnings  
**Performance:** Processes 10,000+ rows in seconds, handles bulk operations  
**Modes:** Command-line interface (CLI) and Graphical user interface (GUI)

## 📁 What You Get

```
data-automation-tool/
├── data_cleaner.py          # Main automation script (CLI)
├── data_cleaner_gui.py      # GUI version with drag-and-drop
├── requirements.txt         # Python dependencies
├── sample_messy_data.csv    # Demo messy data
└── README.md               # Documentation
```

## 💼 Portfolio Value

This tool demonstrates:
- **Advanced Python skills** - Pandas, file I/O, regex, threading, GUI development
- **Enterprise features** - Bulk processing, Excel support, data enrichment
- **User experience** - Both CLI for developers and GUI for business users
- **Production quality** - Error handling, validation, comprehensive reporting
- **Business value** - Saves hours of manual work, scales to handle large datasets
- **Versatility** - Command-line automation + user-friendly interface

## 🔧 Customization & Extension

Easy to extend for specific client needs:
- ✅ Already supports CSV and Excel formats
- Add custom validation rules for specific industries
- Integrate with APIs (email verification, address lookup)
- Connect to databases for direct data cleaning
- Add more enrichment (address parsing, name standardization, company lookup)
- Custom export formats (JSON, XML, database tables)

## 📝 Requirements

- Python 3.7 or higher
- Dependencies (automatically installed via requirements.txt):
  - `pandas` - Data processing
  - `openpyxl` - Excel file support

## 🎓 Why This Tool Lands Jobs

### Freelance Positioning:
- **Not a data entry worker** - Position as "Data Automation Specialist"
- **Scalability proof** - Show you can handle 1000x more volume than manual work
- **Professional deliverables** - Reports, validation, enrichment show expertise
- **Multiple interfaces** - Serve both technical and non-technical clients

### Job Board Keywords:
Search for: "data automation", "Python scripting", "bulk data processing", "data cleaning automation", "Excel automation"

**NOT**: "data entry" (saturated, low-paying market)

### Rate Justification:
- Manual data entry: $5-15/hour, 1,000 rows/day
- Your automation: $40-75/hour, 100,000+ rows/hour
- **10-100x more valuable** to clients

---

## 📞 Get Started

Want a custom data automation solution? I build tools that eliminate repetitive data tasks and save businesses hours of manual work.

**Built by:** Scott Logan  
**Contact:** scottlogan9018@gmail.com  
**Purpose:** Portfolio project demonstrating enterprise data automation capabilities  
**Skills:** Python, Pandas, Data Processing, GUI Development, Automation  
**License:** MIT
