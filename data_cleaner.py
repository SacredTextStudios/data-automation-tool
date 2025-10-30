#!/usr/bin/env python3
"""
Data Automation Tool - Advanced Data Cleaner
Cleans, validates, and standardizes CSV/Excel data files
Supports bulk processing, data enrichment, and advanced validation
"""

import pandas as pd
import re
from pathlib import Path
import sys
from datetime import datetime
import glob
from urllib.parse import urlparse


class DataCleaner:
    def __init__(self, input_file):
        self.input_file = input_file
        self.df = None
        self.stats = {
            'original_rows': 0,
            'duplicates_removed': 0,
            'emails_fixed': 0,
            'phones_fixed': 0,
            'domains_extracted': 0,
            'area_codes_extracted': 0,
            'data_types_detected': 0,
            'errors': [],
            'warnings': []
        }
    
    def load_data(self):
        """Load CSV or Excel file"""
        try:
            file_ext = Path(self.input_file).suffix.lower()
            if file_ext in ['.xlsx', '.xls']:
                self.df = pd.read_excel(self.input_file)
            elif file_ext == '.csv':
                self.df = pd.read_csv(self.input_file)
            else:
                print(f"✗ Unsupported file format: {file_ext}")
                return False
            
            self.stats['original_rows'] = len(self.df)
            print(f"✓ Loaded {len(self.df)} rows from {self.input_file}")
            return True
        except Exception as e:
            print(f"✗ Error loading file: {e}")
            return False
    
    def remove_duplicates(self):
        """Remove duplicate rows"""
        original_count = len(self.df)
        self.df = self.df.drop_duplicates()
        removed = original_count - len(self.df)
        self.stats['duplicates_removed'] = removed
        print(f"✓ Removed {removed} duplicate rows")
    
    def clean_emails(self):
        """Standardize and validate email addresses"""
        if 'email' not in self.df.columns and 'Email' not in self.df.columns:
            return
        
        email_col = 'email' if 'email' in self.df.columns else 'Email'
        
        # Convert to lowercase and strip whitespace
        self.df[email_col] = self.df[email_col].astype(str).str.lower().str.strip()
        
        # Basic email validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        for idx, email in self.df[email_col].items():
            if pd.notna(email) and email != 'nan':
                if not re.match(email_pattern, email):
                    self.stats['errors'].append(f"Row {idx + 2}: Invalid email '{email}'")
                else:
                    self.stats['emails_fixed'] += 1
        
        print(f"✓ Cleaned {self.stats['emails_fixed']} email addresses")
    
    def clean_phones(self):
        """Standardize phone numbers to (XXX) XXX-XXXX format"""
        if 'phone' not in self.df.columns and 'Phone' not in self.df.columns:
            return
        
        phone_col = 'phone' if 'phone' in self.df.columns else 'Phone'
        
        def format_phone(phone):
            if pd.isna(phone):
                return phone
            
            # Remove all non-digit characters
            digits = re.sub(r'\D', '', str(phone))
            
            # Handle 10-digit US numbers
            if len(digits) == 10:
                return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
            elif len(digits) == 11 and digits[0] == '1':
                return f"({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
            else:
                return phone  # Return original if can't format
        
        original = self.df[phone_col].copy()
        self.df[phone_col] = self.df[phone_col].apply(format_phone)
        
        # Count how many were actually changed
        changed = (original != self.df[phone_col]).sum()
        self.stats['phones_fixed'] = changed
        print(f"✓ Standardized {changed} phone numbers")
    
    def remove_empty_rows(self):
        """Remove rows that are completely empty"""
        original_count = len(self.df)
        self.df = self.df.dropna(how='all')
        removed = original_count - len(self.df)
        if removed > 0:
            print(f"✓ Removed {removed} empty rows")
    
    def enrich_data(self):
        """Extract additional insights from data"""
        # Extract company domains from emails
        if 'email' in self.df.columns or 'Email' in self.df.columns:
            email_col = 'email' if 'email' in self.df.columns else 'Email'
            
            def extract_domain(email):
                if pd.notna(email) and '@' in str(email):
                    return str(email).split('@')[1]
                return None
            
            self.df['email_domain'] = self.df[email_col].apply(extract_domain)
            self.stats['domains_extracted'] = self.df['email_domain'].notna().sum()
            if self.stats['domains_extracted'] > 0:
                print(f"✓ Extracted {self.stats['domains_extracted']} email domains")
        
        # Extract area codes from phone numbers
        if 'phone' in self.df.columns or 'Phone' in self.df.columns:
            phone_col = 'phone' if 'phone' in self.df.columns else 'Phone'
            
            def extract_area_code(phone):
                if pd.notna(phone):
                    digits = re.sub(r'\D', '', str(phone))
                    if len(digits) >= 10:
                        return digits[-10:-7] if len(digits) > 10 else digits[:3]
                return None
            
            self.df['area_code'] = self.df[phone_col].apply(extract_area_code)
            self.stats['area_codes_extracted'] = self.df['area_code'].notna().sum()
            if self.stats['area_codes_extracted'] > 0:
                print(f"✓ Extracted {self.stats['area_codes_extracted']} area codes")
        
        # Detect and add data type information
        type_info = []
        for col in self.df.columns:
            dtype = str(self.df[col].dtype)
            null_pct = (self.df[col].isna().sum() / len(self.df)) * 100
            type_info.append(f"{col}: {dtype} ({null_pct:.1f}% null)")
        
        self.stats['data_types_detected'] = len(type_info)
    
    def validate_advanced(self):
        """Perform advanced validation checks"""
        # Check for suspicious patterns
        if 'email' in self.df.columns or 'Email' in self.df.columns:
            email_col = 'email' if 'email' in self.df.columns else 'Email'
            
            # Flag common test/fake emails
            fake_patterns = ['test@', 'example@', 'sample@', 'fake@', 'dummy@']
            for pattern in fake_patterns:
                fake_emails = self.df[self.df[email_col].astype(str).str.contains(pattern, case=False, na=False)]
                if len(fake_emails) > 0:
                    self.stats['warnings'].append(f"Found {len(fake_emails)} potential test/fake emails")
        
        # Check for repeated phone numbers
        if 'phone' in self.df.columns or 'Phone' in self.df.columns:
            phone_col = 'phone' if 'phone' in self.df.columns else 'Phone'
            phone_counts = self.df[phone_col].value_counts()
            repeated = phone_counts[phone_counts > 1]
            if len(repeated) > 0:
                self.stats['warnings'].append(f"Found {len(repeated)} phone numbers used multiple times")
        
        if self.stats['warnings']:
            print(f"⚠ Generated {len(self.stats['warnings'])} warnings (see report)")
    
    def save_cleaned_data(self, output_file):
        """Save cleaned data to CSV or Excel"""
        try:
            file_ext = Path(output_file).suffix.lower()
            if file_ext in ['.xlsx', '.xls']:
                self.df.to_excel(output_file, index=False, engine='openpyxl')
            else:
                self.df.to_csv(output_file, index=False)
            print(f"✓ Saved cleaned data to {output_file}")
            return True
        except Exception as e:
            print(f"✗ Error saving file: {e}")
            return False
    
    def generate_report(self, report_file):
        """Generate cleaning report"""
        report = f"""
DATA CLEANING REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*50}

INPUT FILE: {self.input_file}

STATISTICS:
- Original rows: {self.stats['original_rows']}
- Final rows: {len(self.df)}
- Duplicates removed: {self.stats['duplicates_removed']}
- Emails cleaned: {self.stats['emails_fixed']}
- Phone numbers standardized: {self.stats['phones_fixed']}
- Email domains extracted: {self.stats['domains_extracted']}
- Area codes extracted: {self.stats['area_codes_extracted']}

ERRORS FOUND: {len(self.stats['errors'])}
WARNINGS: {len(self.stats['warnings'])}
"""
        
        if self.stats['errors']:
            report += "\nERROR DETAILS:\n"
            for error in self.stats['errors'][:50]:  # Limit to first 50 errors
                report += f"  - {error}\n"
            
            if len(self.stats['errors']) > 50:
                report += f"  ... and {len(self.stats['errors']) - 50} more errors\n"
        
        if self.stats['warnings']:
            report += "\nWARNINGS:\n"
            for warning in self.stats['warnings']:
                report += f"  - {warning}\n"
        
        try:
            with open(report_file, 'w') as f:
                f.write(report)
            print(f"✓ Generated report: {report_file}")
        except Exception as e:
            print(f"✗ Error generating report: {e}")
        
        return report
    
    def clean(self, output_file=None, report_file=None):
        """Run full cleaning pipeline"""
        print("\n" + "="*50)
        print("DATA CLEANING AUTOMATION TOOL")
        print("="*50 + "\n")
        
        if not self.load_data():
            return False
        
        print("\nCleaning data...")
        self.remove_duplicates()
        self.remove_empty_rows()
        self.clean_emails()
        self.clean_phones()
        
        print("\nEnriching data...")
        self.enrich_data()
        self.validate_advanced()
        
        # Determine output filename
        if output_file is None:
            input_path = Path(self.input_file)
            output_file = input_path.parent / f"{input_path.stem}_cleaned{input_path.suffix}"
        
        if report_file is None:
            report_file = Path(output_file).parent / f"{Path(output_file).stem}_report.txt"
        
        print("\nSaving results...")
        self.save_cleaned_data(output_file)
        self.generate_report(report_file)
        
        print("\n" + "="*50)
        print(f"DONE! Processed {self.stats['original_rows']} rows")
        print(f"Final output: {len(self.df)} rows")
        print("="*50 + "\n")
        
        return True


def bulk_process(input_pattern, output_dir=None):
    """Process multiple files matching a pattern"""
    files = glob.glob(input_pattern)
    
    if not files:
        print(f"No files found matching: {input_pattern}")
        return
    
    print(f"\n{'='*50}")
    print(f"BULK PROCESSING: {len(files)} files found")
    print(f"{'='*50}\n")
    
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    total_stats = {
        'files_processed': 0,
        'total_rows': 0,
        'total_cleaned': 0,
        'total_errors': 0
    }
    
    for i, file_path in enumerate(files, 1):
        print(f"\n[{i}/{len(files)}] Processing: {Path(file_path).name}")
        print("-" * 50)
        
        try:
            cleaner = DataCleaner(file_path)
            
            if output_dir:
                output_name = Path(file_path).stem + "_cleaned" + Path(file_path).suffix
                output_file = Path(output_dir) / output_name
            else:
                output_file = None
            
            if cleaner.clean(output_file):
                total_stats['files_processed'] += 1
                total_stats['total_rows'] += cleaner.stats['original_rows']
                total_stats['total_cleaned'] += len(cleaner.df)
                total_stats['total_errors'] += len(cleaner.stats['errors'])
        except Exception as e:
            print(f"✗ Failed to process {file_path}: {e}")
    
    # Print summary
    print(f"\n\n{'='*50}")
    print("BULK PROCESSING COMPLETE")
    print(f"{'='*50}")
    print(f"Files processed: {total_stats['files_processed']}/{len(files)}")
    print(f"Total rows processed: {total_stats['total_rows']}")
    print(f"Total rows after cleaning: {total_stats['total_cleaned']}")
    print(f"Total errors found: {total_stats['total_errors']}")
    print(f"{'='*50}\n")


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Single file: python data_cleaner.py <input_file> [output_file]")
        print("  Bulk mode:   python data_cleaner.py --bulk <pattern> [output_dir]")
        print("\nExamples:")
        print("  python data_cleaner.py data.csv")
        print("  python data_cleaner.py data.xlsx clean_data.xlsx")
        print("  python data_cleaner.py --bulk *.csv cleaned/")
        print("  python data_cleaner.py --bulk data/*.xlsx output/")
        sys.exit(1)
    
    # Check for bulk mode
    if sys.argv[1] == '--bulk':
        if len(sys.argv) < 3:
            print("Error: --bulk requires a file pattern")
            sys.exit(1)
        
        pattern = sys.argv[2]
        output_dir = sys.argv[3] if len(sys.argv) > 3 else None
        bulk_process(pattern, output_dir)
    else:
        # Single file mode
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        
        cleaner = DataCleaner(input_file)
        cleaner.clean(output_file)


if __name__ == "__main__":
    main()
