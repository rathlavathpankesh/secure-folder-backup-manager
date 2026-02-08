# run_backup.py

import os
import shutil
import logging
from backup_settings import generate_backup_folder_name

logging.basicConfig(
    filename="backup_activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def is_file_changed(src, dest):
    if not os.path.exists(dest):
        return True

    return (
        os.path.getsize(src) != os.path.getsize(dest)
        or os.path.getmtime(src) > os.path.getmtime(dest)
    )

def backup_folder(source, destination, dry_run=True):
    if not os.path.exists(source):
        print("Source folder does not exist.")
        logging.error("Source folder not found: %s", source)
        return

    if not os.path.exists(destination):
        print("Destination folder does not exist.")
        logging.error("Destination folder not found: %s", destination)
        return

    backup_name = generate_backup_folder_name()
    backup_root = os.path.join(destination, backup_name)

    actions = []

    for root, dirs, files in os.walk(source):
        try:
            relative_path = os.path.relpath(root, source)
            target_dir = os.path.join(backup_root, relative_path)

            if not os.path.exists(target_dir):
                actions.append(f"Create directory → {target_dir}")
                if not dry_run:
                    os.makedirs(target_dir, exist_ok=True)
                    logging.info("Created directory: %s", target_dir)

            for file in files:
                src_file = os.path.join(root, file)
                dest_file = os.path.join(target_dir, file)

                if not is_file_changed(src_file, dest_file):
                    actions.append(f"Skip unchanged file → {dest_file}")
                    logging.info("Skipped unchanged file: %s", dest_file)
                    continue

                actions.append(f"Copy '{src_file}' → '{dest_file}'")
                if not dry_run:
                    shutil.copy2(src_file, dest_file)
                    logging.info("Copied file: %s → %s", src_file, dest_file)

        except Exception as e:
            logging.error("Error processing %s: %s", root, str(e))
            print(f"Error processing folder: {root}")

    print("\n--- BACKUP PREVIEW ---")
    for action in actions:
        print(action)

    if dry_run:
        print("\n[DRY RUN MODE] No files were copied.")
        logging.info("Dry-run completed for source: %s", source)
    else:
        print("\nBackup completed successfully.")
        logging.info("Backup completed successfully for source: %s", source)

def main():
    source = input("Enter source folder path: ").strip()
    destination = input("Enter backup destination path: ").strip()
    confirm = input("Run in dry-run mode? (yes/no): ").strip().lower()

    dry_run = True
    if confirm == "no":
        dry_run = False

    backup_folder(source, destination, dry_run)

if __name__ == "__main__":
    main()
