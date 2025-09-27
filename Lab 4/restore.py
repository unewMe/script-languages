import sys
import os
import subprocess
import csv
import shutil
from backup import read_backups_dir,_BACKUP_LOG_NAME



def dir_to_restore():
    if len(sys.argv) > 1:
        return sys.argv[1]
    else:
        return os.getcwd() + "\\" + ".backups"

def backup_history(backups_dir, dict_path):

    if os.path.exists(backups_dir):
        with open(backups_dir + "\\" + _BACKUP_LOG_NAME, 'r') as file:
            csv_reader = csv.DictReader(file)
            return [row for row in csv_reader if dict_path in row['source_file']]
    else:
        raise FileNotFoundError(f"Error: Archive directory '{backups_dir}' does not exist.")


def display_backup_history(backup_history_logs = None):

    if backup_history_logs:
        print("Backups:")
        for i, backup in enumerate(backup_history_logs, start=1):
            print(f"{i}. {backup['date']} - {backup['source_file']}")
    else:
        print(f"No backups found for {dict_path}")

def chosen_backup(backup_history_logs):

    backup_index = int(input("Please select the backup to restore: ")) - 1

    if not (0 <= backup_index < len(backup_history_logs)):
        raise IndexError

    return backup_history_logs[backup_index]

def restore_backup(backups_dir, backup_row, dict_path):

    clear_dir(dict_path)
    try:
        pat = os.path.join(backups_dir, backup_row['backup_file'])
        subprocess.run(['tar', '-xf', pat, '-C', dict_path], check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"An error occurred during backup restoration: {e.stderr}")

def clear_dir(dir_path: str):
    for item in os.listdir(dir_path):
        item_path = os.path.join(dir_path, item)
        if os.path.isfile(item_path) or os.path.islink(item_path):
            os.unlink(item_path)
        elif os.path.isdir(item_path):
            shutil.rmtree(item_path)

if __name__ == '__main__':
    backups_dir = read_backups_dir()
    dict_path = dir_to_restore()
    backup_history_logs = backup_history(backups_dir, dict_path)
    display_backup_history(backup_history_logs)
    try:
        restore_backup(backups_dir,chosen_backup(backup_history_logs), dict_path)
        print("Backup restored successfully")
    except IndexError:
        print("Invalid backup number", file=sys.stderr)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
