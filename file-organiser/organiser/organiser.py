import os
import shutil
import sys

# Get absolute path of organiser.py
current_file = os.path.abspath(__file__)

# Get project root directory (one level up)
project_root = os.path.dirname(os.path.dirname(current_file))

# Add project root to Python module search path
sys.path.append(project_root)
from config.file_types import FILE_CATEGORIES, DEFAULT_CATEGORY

folder_path = sys.argv[1]

print("DEBUG ARG:", sys.argv)

def organize_files(folder_path, dry_run=False):

    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if os.path.isdir(file_path):
            continue    

        extension = os.path.splitext(file)[1].lower()

        category = DEFAULT_CATEGORY

        for folder, extensions in FILE_CATEGORIES.items():
            if extension in extensions:
                category = folder
                break
        category_folder = os.path.join(folder_path, category)

        if not os.path.exists(category_folder):
            os.mkdir(category_folder)

        destination = os.path.join(category_folder, file)
        
        if os.path.exists(destination):
            print("Duplicate found, skipping:", file)
            continue


        try:
            if dry_run:
                print("[DRY RUN] Would move:", file, "→", category)
            else:
                shutil.move(file_path, destination)
                print("Moved:", file, "→", category)

        except Exception as e:
            print("Error moving:", file)
            print(e)

if __name__ == "__main__":
    organize_files(folder_path)
