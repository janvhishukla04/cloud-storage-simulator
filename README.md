# Cloud Storage Simulator

A Python-based CLI tool that simulates AWS S3 cloud storage operations locally.

* Features
- Create and delete storage buckets
- Upload files to buckets
- List files with size and timestamp
- Delete individual files

* Tech Stack
- Python
- OS and file system management
- CLI interface

* How to Use
python storage.py create <bucket-name>
python storage.py upload <bucket-name> <file-path>
python storage.py list <bucket-name>
python storage.py delete <bucket-name> <file-name>
python storage.py remove <bucket-name>

* Example
python storage.py create my-bucket
python storage.py upload my-bucket report.txt
python storage.py list my-bucket