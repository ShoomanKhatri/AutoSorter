import os
import shutil

DOWNLOADS_FOLDER = os.path.expanduser("~/Downloads")
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "ZIPs": [".zip", ".rar"],
    "Docs": [".docx", ".txt", ".pptx", ".xlsx"],
    "Others": []
}

def get_category(file_name):
    ext = os.path.splitext(file_name)[1].lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def organize_downloads():
    for file_name in os.listdir(DOWNLOADS_FOLDER):
        file_path = os.path.join(DOWNLOADS_FOLDER, file_name)

        if os.path.isfile(file_path):
            category = get_category(file_name)
            target_dir = os.path.join(DOWNLOADS_FOLDER, category)
            os.makedirs(target_dir, exist_ok=True)

            shutil.move(file_path, os.path.join(target_dir, file_name))
            print(f"Moved {file_name} to {category}/")

if __name__ == "__main__":
    organize_downloads()
