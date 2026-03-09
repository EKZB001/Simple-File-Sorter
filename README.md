# Simple File Sorter

A Python script that automatically organizes files in a specified directory by moving them into subdirectories based on their file extensions. 

## Features

The script categorizes files into the following folders:
- **images** (e.g., `.png`, `.jpg`, `.svg`)
- **documents** (e.g., `.pdf`, `.docx`, `.txt`)
- **videos** (e.g., `.mp4`, `.mkv`, `.mov`)
- **audio** (e.g., `.mp3`, `.wav`)
- **archives** (e.g., `.zip`, `.rar`, `.7z`)
- **executables** (e.g., `.exe`, `.msi`)
- **code** (e.g., `.py`, `.js`, `.html`, `.cpp`)
- **design** (e.g., `.psd`, `.ai`, `.fig`)
- **fonts** (e.g., `.ttf`, `.otf`)
- **other** (files with unrecognized or no extensions)

## Usage

1. Run the script:
   ```bash
   python fileSorter.py
   ```
2. The script will prompt you to enter the path of the folder you want to sort:
   ```
   Enter the path to the folder:
   ```
3. Type or paste the absolute path to your target directory and press Enter. The script will automatically create the category folders (if they don't exist) and move all files into their appropriate locations.

## Requirements
- Python 3.x 
- No external dependencies required (uses built-in `pathlib` and `shutil` libraries).
