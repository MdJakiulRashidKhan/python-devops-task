import shutil
import os

source_file = "app.log"

if os.path.exists(source_file):
    for i in range(1, 6):
        shutil.copy(source_file, f"app_{i}.log")
    print("Log files created successfully")
else:
    print("app.log not found")
