import os
import shutil
import json
from datetime import datetime

STORAGE_DIR = "buckets"

def create_bucket(bucket_name):
    path = os.path.join(STORAGE_DIR, bucket_name)
    if os.path.exists(path):
        print(f"Bucket '{bucket_name}' already exists")
        return
    os.makedirs(path)
    print(f"Bucket '{bucket_name}' created successfully")

def upload_file(bucket_name, file_path):
    bucket_path = os.path.join(STORAGE_DIR, bucket_name)
    if not os.path.exists(bucket_path):
        print(f"Bucket '{bucket_name}' does not exist")
        return
    file_name = os.path.basename(file_path)
    dest = os.path.join(bucket_path, file_name)
    shutil.copy2(file_path, dest)
    print(f"Uploaded '{file_name}' to bucket '{bucket_name}'")

def list_files(bucket_name):
    bucket_path = os.path.join(STORAGE_DIR, bucket_name)
    if not os.path.exists(bucket_path):
        print(f"Bucket '{bucket_name}' does not exist")
        return
    files = os.listdir(bucket_path)
    if not files:
        print(f"Bucket '{bucket_name}' is empty")
        return
    print(f"\nFiles in '{bucket_name}':")
    for f in files:
        full_path = os.path.join(bucket_path, f)
        size = os.path.getsize(full_path)
        modified = datetime.fromtimestamp(os.path.getmtime(full_path))
        print(f"  - {f} | {size} bytes | {modified}")

def delete_file(bucket_name, file_name):
    file_path = os.path.join(STORAGE_DIR, bucket_name, file_name)
    if not os.path.exists(file_path):
        print(f"File '{file_name}' not found in bucket '{bucket_name}'")
        return
    os.remove(file_path)
    print(f"Deleted '{file_name}' from bucket '{bucket_name}'")

def delete_bucket(bucket_name):
    bucket_path = os.path.join(STORAGE_DIR, bucket_name)
    if not os.path.exists(bucket_path):
        print(f"Bucket '{bucket_name}' does not exist")
        return
    shutil.rmtree(bucket_path)
    print(f"Bucket '{bucket_name}' deleted")

# Main program
if __name__ == "__main__":
    import sys
    os.makedirs(STORAGE_DIR, exist_ok=True)

    if len(sys.argv) < 2:
        print("""
Usage:
  python storage.py create <bucket>
  python storage.py upload <bucket> <file>
  python storage.py list <bucket>
  python storage.py delete <bucket> <file>
  python storage.py remove <bucket>
        """)
        sys.exit(1)

    command = sys.argv[1]

    if command == "create":
        create_bucket(sys.argv[2])
    elif command == "upload":
        upload_file(sys.argv[2], sys.argv[3])
    elif command == "list":
        list_files(sys.argv[2])
    elif command == "delete":
        delete_file(sys.argv[2], sys.argv[3])
    elif command == "remove":
        delete_bucket(sys.argv[2])
    else:
        print(f"Unknown command: {command}")