#!/usr/bin/env python3
"""
Data Automation Tool - GUI Version
Simple drag-and-drop interface for non-technical users
"""

import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from pathlib import Path
import threading
from data_cleaner import DataCleaner, bulk_process
import sys
from io import StringIO


class DataCleanerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Data Automation Tool")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Header
        header = tk.Frame(root, bg="#2196F3", height=80)
        header.pack(fill=tk.X)
        
        title = tk.Label(
            header, 
            text="Data Automation Tool", 
            font=("Arial", 20, "bold"),
            bg="#2196F3",
            fg="white"
        )
        title.pack(pady=20)
        
        subtitle = tk.Label(
            header,
            text="Clean, validate, and standardize your data files",
            font=("Arial", 10),
            bg="#2196F3",
            fg="white"
        )
        subtitle.pack()
        
        # Main container
        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # File selection
        file_frame = tk.LabelFrame(main_frame, text="Select Files", padx=10, pady=10)
        file_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.file_label = tk.Label(file_frame, text="No files selected", fg="gray")
        self.file_label.pack(anchor=tk.W, pady=5)
        
        button_frame = tk.Frame(file_frame)
        button_frame.pack(fill=tk.X)
        
        ttk.Button(
            button_frame,
            text="Select Single File",
            command=self.select_file
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            button_frame,
            text="Select Multiple Files",
            command=self.select_multiple_files
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            button_frame,
            text="Select Folder",
            command=self.select_folder
        ).pack(side=tk.LEFT)
        
        # Options
        options_frame = tk.LabelFrame(main_frame, text="Options", padx=10, pady=10)
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.output_dir_var = tk.StringVar()
        tk.Checkbutton(
            options_frame,
            text="Save to custom output folder",
            variable=self.output_dir_var,
            command=self.toggle_output_dir
        ).pack(anchor=tk.W)
        
        self.output_frame = tk.Frame(options_frame)
        self.output_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.output_path = tk.StringVar()
        tk.Entry(
            self.output_frame,
            textvariable=self.output_path,
            state="disabled"
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.browse_btn = ttk.Button(
            self.output_frame,
            text="Browse",
            command=self.select_output_dir,
            state="disabled"
        )
        self.browse_btn.pack(side=tk.LEFT)
        
        # Process button
        self.process_btn = ttk.Button(
            main_frame,
            text="Clean Data",
            command=self.process_files,
            state="disabled"
        )
        self.process_btn.pack(pady=10)
        
        # Progress
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(0, 10))
        
        # Output log
        log_frame = tk.LabelFrame(main_frame, text="Output Log", padx=10, pady=10)
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=15,
            font=("Consolas", 9),
            bg="#1e1e1e",
            fg="#00ff00"
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # State
        self.selected_files = []
        self.processing = False
        
    def log(self, message):
        """Add message to log"""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update()
        
    def select_file(self):
        """Select a single file"""
        file_path = filedialog.askopenfilename(
            title="Select Data File",
            filetypes=[
                ("Data files", "*.csv *.xlsx *.xls"),
                ("CSV files", "*.csv"),
                ("Excel files", "*.xlsx *.xls"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.selected_files = [file_path]
            self.file_label.config(text=f"Selected: {Path(file_path).name}", fg="black")
            self.process_btn.config(state="normal")
    
    def select_multiple_files(self):
        """Select multiple files"""
        file_paths = filedialog.askopenfilenames(
            title="Select Data Files",
            filetypes=[
                ("Data files", "*.csv *.xlsx *.xls"),
                ("CSV files", "*.csv"),
                ("Excel files", "*.xlsx *.xls"),
                ("All files", "*.*")
            ]
        )
        
        if file_paths:
            self.selected_files = list(file_paths)
            self.file_label.config(
                text=f"Selected: {len(self.selected_files)} files",
                fg="black"
            )
            self.process_btn.config(state="normal")
    
    def select_folder(self):
        """Select a folder to process all files"""
        folder_path = filedialog.askdirectory(title="Select Folder")
        
        if folder_path:
            # Find all CSV and Excel files
            files = []
            for ext in ['*.csv', '*.xlsx', '*.xls']:
                files.extend(Path(folder_path).glob(ext))
            
            if files:
                self.selected_files = [str(f) for f in files]
                self.file_label.config(
                    text=f"Selected: {len(self.selected_files)} files from folder",
                    fg="black"
                )
                self.process_btn.config(state="normal")
            else:
                messagebox.showwarning(
                    "No Files Found",
                    "No CSV or Excel files found in the selected folder."
                )
    
    def toggle_output_dir(self):
        """Toggle custom output directory"""
        if self.output_dir_var.get():
            self.output_path.config(state="normal")
            self.browse_btn.config(state="normal")
        else:
            self.output_path.config(state="disabled")
            self.browse_btn.config(state="disabled")
            self.output_path.set("")
    
    def select_output_dir(self):
        """Select output directory"""
        folder_path = filedialog.askdirectory(title="Select Output Folder")
        if folder_path:
            self.output_path.set(folder_path)
    
    def process_files(self):
        """Process selected files in background thread"""
        if self.processing:
            return
        
        self.processing = True
        self.process_btn.config(state="disabled")
        self.progress.start()
        self.log_text.delete(1.0, tk.END)
        
        # Run in background thread
        thread = threading.Thread(target=self._process_thread)
        thread.daemon = True
        thread.start()
    
    def _process_thread(self):
        """Background processing thread"""
        try:
            # Redirect stdout to log
            old_stdout = sys.stdout
            sys.stdout = self._LogRedirector(self.log)
            
            output_dir = self.output_path.get() if self.output_dir_var.get() else None
            
            if len(self.selected_files) == 1:
                # Single file
                self.log(f"Processing single file: {Path(self.selected_files[0]).name}\n")
                cleaner = DataCleaner(self.selected_files[0])
                
                if output_dir:
                    output_file = Path(output_dir) / f"{Path(self.selected_files[0]).stem}_cleaned{Path(self.selected_files[0]).suffix}"
                    cleaner.clean(str(output_file))
                else:
                    cleaner.clean()
            else:
                # Multiple files
                self.log(f"Processing {len(self.selected_files)} files in bulk mode\n")
                
                # Create temp pattern file list
                for i, file_path in enumerate(self.selected_files):
                    self.log(f"\n[{i+1}/{len(self.selected_files)}] {Path(file_path).name}")
                    self.log("-" * 50)
                    
                    cleaner = DataCleaner(file_path)
                    
                    if output_dir:
                        output_file = Path(output_dir) / f"{Path(file_path).stem}_cleaned{Path(file_path).suffix}"
                        cleaner.clean(str(output_file))
                    else:
                        cleaner.clean()
            
            self.log("\n" + "="*50)
            self.log("✓ ALL FILES PROCESSED SUCCESSFULLY!")
            self.log("="*50)
            
            # Restore stdout
            sys.stdout = old_stdout
            
            # Show success message
            self.root.after(0, lambda: messagebox.showinfo(
                "Success",
                f"Successfully processed {len(self.selected_files)} file(s)!"
            ))
            
        except Exception as e:
            sys.stdout = old_stdout
            self.log(f"\n✗ ERROR: {str(e)}")
            self.root.after(0, lambda: messagebox.showerror(
                "Error",
                f"An error occurred: {str(e)}"
            ))
        finally:
            self.root.after(0, self._finish_processing)
    
    def _finish_processing(self):
        """Clean up after processing"""
        self.progress.stop()
        self.processing = False
        self.process_btn.config(state="normal")
    
    class _LogRedirector:
        """Redirect print statements to GUI log"""
        def __init__(self, log_func):
            self.log_func = log_func
        
        def write(self, message):
            if message.strip():
                self.log_func(message.rstrip())
        
        def flush(self):
            pass


def main():
    root = tk.Tk()
    app = DataCleanerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
