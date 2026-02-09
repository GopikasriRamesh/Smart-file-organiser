from organiser.organiser import organize_files
import sys

folder_path =sys.argv[1]

organize_files(folder_path, dry_run=True)

