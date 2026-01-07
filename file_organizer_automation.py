# This script organizes files in the Downloads folder by moving them into subfolders based on their file types.

import os
import shutil

# Define source folder (Downloads)
downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
# Alternatively, you can specify the path directly if needed


# Define where to move files based on file extensions
file_type_folders = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Videos': ['.mp4', '.mkv', '.avi'],
    'Executables': ['.exe', '.msi'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java'],
    'Others': []  # Everything else goes here
}

# Function to find category
def get_category(file_extension):
    for category, extensions in file_type_folders.items():
        if file_extension.lower() in extensions:
            return category
    return 'Others'

# Organize files
def organize_downloads():
    for filename in os.listdir(downloads_folder):
        file_path = os.path.join(downloads_folder, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        file_ext = os.path.splitext(filename)[1]
        category = get_category(file_ext)

        target_folder = os.path.join(downloads_folder, category)

        # Create folder if it doesn’t exist
        os.makedirs(target_folder, exist_ok=True)

        # Define target path
        target_path = os.path.join(target_folder, filename)

        # Move file
        shutil.move(file_path, target_path)
        print(f"Moved {filename} to {category}/")

    print("Downloads folder organized by file types.")

# Run the function
organize_downloads()