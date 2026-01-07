# This script renames files in a specified folder to a new naming convention.
# It uses the os module to list files and rename them sequentially.

import os

folder_path = r"Path\to\your\folder"  # Change this to your folder path
files = os.listdir(folder_path)

for index, file in enumerate(files):
    old_path = os.path.join(folder_path, file)
    new_name = f"recent_file{index}.txt"
    new_path = os.path.join(folder_path, new_name)

    os.rename(old_path, new_path)

print("files renamed successfully")
