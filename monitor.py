
import os
import shutil
from datetime import datetime


# 1. Disk Usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    return total, used, free


# 2. Human Readable File Size
def human_size(num_bytes):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.2f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.2f} PB"


# 3. Calculate Folder Size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)
            except OSError:
                continue

    return total_size


# 4. Find Largest Files
def largest_files(path, n=5):
    file_list = []

    for root, dirs, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))
            except OSError:
                continue

    file_list.sort(reverse=True)
    return file_list[:n]


# 5. Count Files by Extension (Optional)
def count_extensions(path):
    extension_count = {}

    for root, dirs, files in os.walk(path):
        for name in files:
            extension = os.path.splitext(name)[1].lower()

            if extension:
                extension_count[extension] = (
                    extension_count.get(extension, 0) + 1
                )

    return extension_count


# 6. Generate Health Report
def generate_report():

    path = input(
        "Enter folder path to scan (Press Enter for current folder): "
    )

    if not path.strip():
        path = os.getcwd()

    path = os.path.abspath(os.path.expanduser(path))

    if not os.path.isdir(path):
        print("Error: Folder does not exist. Please enter a valid path.")
        return

    total, used, free = disk_usage(os.path.abspath(os.sep))

    size = folder_size(path)
    big_files = largest_files(path, 5)
    extensions = count_extensions(path)

    now = datetime.now()
    free_percent = (free / total) * 100

    print("\n========== SYSTEM HEALTH REPORT ==========")
    print("Date and Time:", now)
    print("Total Disk Space:", human_size(total))
    print("Used Disk Space:", human_size(used))
    print("Free Disk Space:", human_size(free))
    print("Free Disk Percentage:", f"{free_percent:.2f}%")

    print("\nFolder Scanned:", path)
    print("Folder Size:", human_size(size))

    print("\nTop 5 Largest Files:")

    for file_size, file_path in big_files:
        print(os.path.basename(file_path), "-", human_size(file_size))

    print("\nFile Count by Extension:")

    for ext, count in sorted(extensions.items()):
        print(ext, ":", count)

    print("\n==========================================")

    # 7. Save Summary in Log File
    summary = (
        f"{now} | Free Disk: {free_percent:.2f}% | "
        f"Folder Size: {human_size(size)}\n"
    )

    with open("health_log.txt", "a", encoding="utf-8") as log:
        log.write(summary)

    print("\nReport saved successfully in health_log.txt")


# 8. Run Program
if __name__ == "__main__":
    generate_report()
