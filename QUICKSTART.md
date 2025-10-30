# Quick Start Guide

## 🚀 Get Running in 2 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Try the Demo

**Option A: Command Line**
```bash
python data_cleaner.py sample_messy_data.csv
```

**Option B: GUI (Easiest)**
```bash
python data_cleaner_gui.py
```
Then drag and drop `sample_messy_data.csv`

### Step 3: Check the Results

Look for these new files:
- `sample_messy_data_cleaned.csv` - Your cleaned data
- `sample_messy_data_cleaned_report.txt` - Detailed statistics

## 📋 Common Use Cases

### Clean a Single File
```bash
python data_cleaner.py your_data.csv
```

### Clean an Excel File
```bash
python data_cleaner.py contacts.xlsx clean_contacts.xlsx
```

### Clean All Files in a Folder
```bash
python data_cleaner.py --bulk *.csv output_folder/
```

### Process Multiple Specific Files
Use the GUI and select multiple files at once!

## 💡 Tips

1. **Always check the report** - It tells you what was fixed and any errors found
2. **Start with a copy** - Tool creates new files, but be safe
3. **Use bulk mode** for 10+ files - Much faster than one-by-one
4. **Try the GUI first** if you're not comfortable with command line

## 🎯 What Gets Cleaned?

- ✅ Duplicate rows removed
- ✅ Emails standardized (lowercase, trimmed)
- ✅ Phone numbers formatted: (XXX) XXX-XXXX
- ✅ Empty rows removed
- ✅ Email domains extracted
- ✅ Area codes extracted
- ✅ Fake/test data flagged

## ❓ Troubleshooting

**Error: "pandas not found"**
→ Run: `pip install -r requirements.txt`

**Error: "openpyxl not found"**
→ Run: `pip install openpyxl`

**GUI won't open**
→ Your system might not have Tkinter. Use command line instead.

**File won't process**
→ Check the file isn't open in Excel. Close it and try again.

## 🔥 Next Steps

1. Try it on your own data files
2. Customize the validation rules in `data_cleaner.py`
3. Add this to your portfolio/GitHub
4. Use in your freelance proposals!
