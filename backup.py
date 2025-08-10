import os
import sys
import shutil
from datetime import datetime

def append_timestamp(filename):
    """Append a timestamp to the filename before the extension."""
    base, ext = os.path.splitext(filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{base}_{timestamp}{ext}"

def backup_files(src_dir, dest_dir):
    # Check if source directory exists
    if not os.path.isdir(src_dir):
        print(f"❌ Source directory does not exist: {src_dir}")
        return

    # Check if destination directory exists
    if not os.path.isdir(dest_dir):
        print(f"❌ Destination directory does not exist: {dest_dir}")
        return

    try:
        files = os.listdir(src_dir)
        if not files:
            print("⚠️ No files found in the source directory.")
            return

        for file_name in files:
            src_file = os.path.join(src_dir, file_name)
            dest_file = os.path.join(dest_dir, file_name)

            # Skip subdirectories
            if os.path.isdir(src_file):
                continue

            # If file already exists in destination, rename with timestamp
            if os.path.exists(dest_file):
                file_name = append_timestamp(file_name)
                dest_file = os.path.join(dest_dir, file_name)

            shutil.copy2(src_file, dest_file)
            print(f"✅ Copied: {src_file} -> {dest_file}")

        print("📦 Backup completed successfully.")

    except Exception as e:
        print(f"❌ An error occurred during backup: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python backup.py <source_directory> <destination_directory>")
    else:
        source_directory = sys.argv[1]
        destination_directory = sys.argv[2]
        backup_files(source_directory, destination_directory)
