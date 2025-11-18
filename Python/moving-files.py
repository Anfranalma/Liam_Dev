import os
import shutil
from datetime import datetime

# Set the directory where files are located
directory = r"C:\Users\Manfariel\Downloads\COPY-SUPER-TECH"  # Change this to your folder

# Ensure the directory exists
if not os.path.exists(directory):
    print(f"Directory '{directory}' does not exist.")
    exit()

# Get all files in the directory
files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

# Dictionary to store files grouped by modified time (hour and minute)
file_groups = {}

for file in files:
    file_path = os.path.join(directory, file)
    
    # Get the modified time (accurate to the minute)
    modified_time = os.path.getmtime(file_path)
    modified_datetime = datetime.fromtimestamp(modified_time)
    
    # Time key (HHhMM format, e.g., "12h31")
    time_key = modified_datetime.strftime("%Hh%M")
    
    if time_key not in file_groups:
        file_groups[time_key] = []
    
    file_groups[time_key].append(file)

# Process each time group and move files into corresponding folders
for time_key, files in file_groups.items():
    folder_name = f"Selection_{time_key}"  # Example: "Selection_12h31"
    folder_path = os.path.join(directory, folder_name)
    os.makedirs(folder_path, exist_ok=True)  # Create the folder

    for file in files:
        src_path = os.path.join(directory, file)
        dest_path = os.path.join(folder_path, file)
        shutil.move(src_path, dest_path)  # Move file to the time-specific folder

print("Files organized into time-specific folders successfully!")
