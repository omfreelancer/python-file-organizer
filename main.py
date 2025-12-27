import os
import shutil

from config import CATEGORIES, DEFAULT_CATEGORY

TARGET_FOLDER = "test_folder"

if not os.path.exists(TARGET_FOLDER):
    print(f"Error: '{TARGET_FOLDER}' does not exist.")
    exit()

if not os.path.isdir(TARGET_FOLDER):
    print(f"Error: '{TARGET_FOLDER}' is not a folder.")
    exit()

items = os.listdir(TARGET_FOLDER)

for item_name in items:
    item_path = os.path.join(TARGET_FOLDER, item_name)

    if os.path.isdir(item_path):
        continue

    if item_name in CATEGORIES.keys() or item_name == DEFAULT_CATEGORY:
        continue

    name, extension = os.path.splitext(item_name)

    extension = extension.lower().lstrip(".")

    category = DEFAULT_CATEGORY

    for category_name, extensions in CATEGORIES.items():
        if extension in extensions:
            category = category_name
            break

    print(item_name, "->", category)

    destination_folder = os.path.join(TARGET_FOLDER, category)

    if not os.path.exists(destination_folder):
        os.mkdir(destination_folder)

    destination_path = os.path.join(destination_folder, item_name)

    if os.path.exists(destination_path):
        print(f"Skipped {item_name} (already exists in {category}/)")
        continue

    shutil.move(item_path, destination_path)

    print(f"Moved {item_name} -> {category}/")

print("Done! Files organized successfully.")