import os
import shutil

categories = {
    "Images": [
        ".jpg", ".jpeg", ".png", ".webp", ".gif",
        ".bmp", ".svg", ".heic", ".tiff", ".tif",
        ".avif", ".ico"
    ],

    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov", ".webm",
        ".flv", ".wmv", ".m4v", ".3gp", ".ts"
    ],

    "Audio": [
        ".mp3", ".wav", ".flac", ".aac",
        ".ogg", ".m4a", ".opus", ".wma"
    ],

    "Documents": [
        ".pdf", ".doc", ".docx", ".txt",
        ".rtf", ".odt"
    ],

    "Ebooks": [
        ".epub", ".mobi", ".azw",
        ".azw3", ".fb2", ".djvu"
    ],

    "Archives": [
        ".zip", ".rar", ".7z", ".tar",
        ".gz", ".bz2", ".xz", ".zst"
    ],

    "Applications": [
        ".exe", ".msi", ".apk", ".xapk",
        ".msix", ".deb", ".rpm", ".appimage"
    ],

    "Disk Images": [
        ".iso", ".img", ".dmg",
        ".vhd", ".vhdx", ".vmdk"
    ],

    "Subtitles": [
        ".srt", ".ass", ".ssa", ".vtt", ".sub"
    ],

    "Spreadsheets": [
        ".xls", ".xlsx", ".csv", ".ods", ".tsv"
    ],

    "Presentations": [
        ".ppt", ".pptx", ".odp"
    ],

    "Programming": [
        ".py", ".c", ".cpp", ".h", ".java",
        ".js", ".tsx", ".html", ".css", ".sql",
        ".php", ".sh", ".bat", ".ps1"
    ],

    "Data": [
        ".json", ".xml", ".yaml", ".yml",
        ".toml", ".db", ".sqlite"
    ],

    "Fonts": [
        ".ttf", ".otf", ".woff", ".woff2"
    ],

    "Torrents": [".torrent"],

    "Design": [
        ".psd", ".ai", ".fig", ".xd",
        ".blend", ".stl", ".obj"
    ]
}

folder = input("Enter folder path: ").strip('"')

if not os.path.isdir(folder):
    print("Invalid folder path!")
    exit()

files = os.listdir(folder)

moved = 0
skipped = 0
failed = 0

print("\n1. Preview only")
print("2. Organize files")

mode = input("\nSelect mode: ")

if mode not in ["1", "2"]:
    print("Invalid option!")
    exit()

if mode == "2":
    confirm = input("Move files? (y/n): ")

    if confirm.lower() != "y":
        print("Operation cancelled.")
        exit()

for file in files:
    file_path = os.path.join(folder, file)

    if not os.path.isfile(file_path) or os.path.islink(file_path):
        skipped += 1
        continue

    name, extension = os.path.splitext(file)
    extension = extension.lower()

    if extension in [".crdownload", ".part", ".tmp"]:
        skipped += 1
        continue

    category = "Others"

    for key, extensions in categories.items():
        if extension in extensions:
            category = key
            break

    destination = os.path.join(folder, category)

    if mode == "1":
        print(file, "->", category)
        continue

    try:
        os.makedirs(destination, exist_ok=True)

        new_path = os.path.join(destination, file)
        counter = 1

        while os.path.lexists(new_path):
            new_name = f"{name}_{counter}{extension}"
            new_path = os.path.join(destination, new_name)
            counter += 1

        shutil.move(file_path, new_path)
        print(file, "->", category)
        moved += 1

    except OSError as error:
        print("Failed to move:", file, error)
        failed += 1

print("\n========== SUMMARY ==========")
print("Files moved:", moved)
print("Items skipped:", skipped)
print("Failed operations:", failed)
print("=============================")