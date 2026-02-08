# backup_settings.py

from datetime import datetime

# Timestamp format for backup folders
TIMESTAMP_FORMAT = "%Y-%m-%d_%H-%M-%S"

def generate_backup_folder_name():
    return datetime.now().strftime(TIMESTAMP_FORMAT)
