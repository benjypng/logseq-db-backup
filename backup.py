import sqlite3
import shutil
import os
import argparse
from datetime import datetime

def create_snapshot(live_dir, backup_root):
    live_db_full_path = os.path.join(live_dir, 'db.sqlite')
    live_assets_path = os.path.join(live_dir, 'assets')

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    snapshot_dir = os.path.join(backup_root, timestamp)
    
    backup_db_path = os.path.join(snapshot_dir, 'db.sqlite')
    backup_assets_path = os.path.join(snapshot_dir, 'assets')

    try:
        os.makedirs(snapshot_dir, exist_ok=True)
        print(f"Creating snapshot folder: {snapshot_dir}")
    except OSError as e:
        print(f"Error creating directory: {e}")
        return

    try:
        conn = sqlite3.connect(live_db_full_path)
        print("SQLite backup starting...")
        
        conn.execute(f"VACUUM INTO '{backup_db_path}'")
        
        print(f"SQLite DB saved.")
        conn.close()
    except sqlite3.Error as e:
        print(f"SQLite Error: {e}")
        shutil.rmtree(snapshot_dir) 
        return

    print("Assets backup starting...")
    
    try:
        shutil.copytree(live_assets_path, backup_assets_path)
        print(f"Assets copied successfully.")
    except Exception as e:
        print(f"Assets Error: {e}")

    print("Snapshot complete!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Backup Logseq Graph")
    
    parser.add_argument("--dir", required=True, help="Path to the live Logseq graph directory")
    parser.add_argument("--backup-dir", required=True, help="Root directory for backups")

    args = parser.parse_args()

    create_snapshot(args.dir, args.backup_dir)
