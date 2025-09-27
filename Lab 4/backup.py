import subprocess
import os
import sys
import csv
from datetime import datetime


_BACKUP_LOG_NAME = "backup_history.csv"


def keep_backup_record(backup_dir, backup_record):
    backup_log_path = os.path.join(backup_dir, _BACKUP_LOG_NAME)

    if os.path.exists(backup_log_path):
        with open(backup_log_path, 'a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=backup_record.keys())
            writer.writerow(backup_record)
    else:
        with open(backup_log_path, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=backup_record.keys())
            writer.writeheader()
            writer.writerow(backup_record)
def create_backup(file_path,backup_dir):

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File {file_path} not found")

    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)

    timestamp = datetime.now().strftime('%Y_%m_%d-%H_%M_%S')
    backup_name = f"{os.path.basename(file_path)}-{timestamp}.zip"
    backup_path = os.path.join(backup_dir, backup_name)

    try:
        subprocess.run(['zip','-j','-r',backup_path,backup_name, file_path])
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"An error occurred during backup creation: {e.stderr}")

    keep_backup_record(backup_dir, {
        'date': timestamp,
        'source_file': file_path,
        'backup_file': backup_name
    })
    return backup_name


def read_backups_dir(default = '~\\.backups'):
    return os.path.expanduser(os.getenv('BACKUPS_DIR', default))

if __name__ == '__main__':
    try:
        file_path = sys.argv[1]
        print(f"Backup created: {create_backup(file_path, read_backups_dir())}")
    except IndexError:
        print("Please provide a file path", file=sys.stderr)
    except FileNotFoundError as e:
        print(str(e), file=sys.stderr)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)

