        Secure Folder Backup Manager
Project Overview

Secure Folder Backup Manager is a Python-based backup utility designed to safely copy files from a source directory to a backup location while preserving the folder structure.
The project focuses on data safety, reliability, and efficiency, which are critical aspects of real-world backup systems.

This tool was developed as part of my internship to practice system-level automation, safe file handling, and responsible scripting.

Key Features

1.Safe folder backup (copy-based, no deletion)
2.Preserves original directory structure
3.Dry-run mode to preview backup actions
4.Timestamped backup folders
5.Incremental backup (copies only new or modified files)
6.Logging of backup actions and errors
7.Graceful error handling

Project Structure

secure_backup_manager/
├── run_backup.py          # Main backup script
├── backup_settings.py    # Configuration and timestamp handling
├── backup_activity.log   # Backup logs
├── test_source/           # Sample source folder for testing
├── test_backup/           # Backup destination folder
└── README.md              # Project documentation

How to Run the Project

1.Ensure Python 3 is installed
2.Open a terminal inside the project folder
3.Run the script:
==> python run_backup.py
4.Enter:
1.Source folder path (e.g., test_source)
2.Backup destination path (e.g., test_backup)
3.Choose dry-run mode (yes) for preview or no to perform backup

How the Backup Works

1.The script scans the source folder recursively
2.A timestamped backup directory is created
3.Files are copied while preserving structure
4.Existing unchanged files are skipped (incremental backup)
4.All actions are logged for traceability
Dry-run mode allows users to preview actions before copying any files.

What I Learned

1.Implementing safe file operations using Python
2.Importance of dry-run mode for sensitive operations
3.Designing incremental backup logic
4.Using logging for traceability and debugging
5.Writing scripts that prioritize reliability and data protection

Challenges Faced

Handling file operations safely without overwriting data or causing accidental loss required careful planning and testing.

Solution

I implemented dry-run previews, incremental backup checks, and logging to ensure backups are safe, efficient, and verifiable.

Future Improvements

1.Add compression support (ZIP backups)
2.Add backup rotation for old backups
3.Support command-line arguments
4.Add optional scheduling support

Final Notes

1.This project prioritizes safety over speed
2.Test folders were used to avoid real data loss
3.The design reflects real-world backup tool behavior

Author

Developed as part of an internship to practice Python automation, file system handling, and system utility design.