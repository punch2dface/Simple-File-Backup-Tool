# Simple Backup Tool

This is a small Python script I built as part of my learning journey. The goal was to create a simple backup tool that copies all files from a source folder to a destination folder.

It includes:
- Reading user input for source and destination paths
- Creating the destination folder if it doesn’t exist
- Copying files using shutil.copy2()
- Handling common errors (missing folders, permission issues, unreadable files, etc.)
- Printing a summary when the backup finishes

The script uses pathlib for all file handling and includes full try/except blocks so it can run safely without crashing.

# How to run
1. Open a terminal
2. Navigate to the folder containing the script
3. Run:
    - python file_backup_tool.py
4. Enter the source and destination folders when prompted

# What I learned
- Using pathlib to work with files and directories
- Catching specific exceptions
- Using loops to process files
- Safely copying files using shutil.copy2()
- Writing beginner-friendly, portfolio-ready code