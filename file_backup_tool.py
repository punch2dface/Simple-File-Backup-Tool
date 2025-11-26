# Simle File Backup Tool

'''
Goal:
1. Ask the user for:
    - a source folder
    - a destination folder
2. Creates the destination folder if it does not exists
3. Copies all files from source to destination
4. Prints what was copied
5. Skips folders and only copies files
6. Handles errors gracefully. 
'''

from pathlib import Path
import shutil
import sys

print("=== Simple Backup Tool ===")

# Get Source Folder
source = Path(input("Enter source folder: ").strip())    

# Check if source folder exists
if not source.exists() or not source.is_dir():
    print("Source folder does not exists.")
    sys.exit()  # exit if folder does not exists

# Get Destination Folder
dest = Path(input("Enter destination folder: ").strip())

try:
    # Create a destination directory. Prevent errors if it already exists.
    dest.mkdir(exist_ok=True)
except PermissionError:
    print("Error: Permission denied. Cannot create destination folder.")
    sys.exit()
except FileExistsError:
    print("Error: a file with the same name as the destination folder already exists.")
    sys.exit()
except Exception as e:
    print("Unexpected error while creating destination: ", e)
    sys.exit()


item_count = 0
skipped = 0

# iterate through the source folder
for item in source.iterdir():
    # check if each item is a file
    if item.is_file():
        try:
            # copy the file to the destination folder.
            shutil.copy2(item, dest / item.name)
            item_count += 1
        except PermissionError:
            print(f"Skipped (permission denied): {item.name}")
            skipped += 1
        except FileNotFoundError:
            print(f"Skipped (file disappeared): {item.name}")
            skipped += 1
        except shutil.SameFileError:
            print(f"Skipped (same file): {item.name}")
            skipped += 1

# --- Summary ---
print("\n=== Backup Complete ===")
print(f"Files copied: {item_count}")
print(f"Files skipped: {skipped}")
print(f"Destination: {dest.resolve()}")
