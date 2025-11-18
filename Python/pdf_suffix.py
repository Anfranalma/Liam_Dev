import os

# Specify the folder path where the PDF files are located
folder_path = "/mnt/c/Users/user/Desktop/Considerados/Starts"

# Get a list of all files in the folder
file_list = os.listdir(folder_path)

# Iterate through the list of files
for file_name in file_list:
    if file_name.endswith(".pdf"):  # Check if the file is a PDF
        new_file_name = "PYY_" + file_name  # Add "Python_" prefix
        old_file_path = os.path.join(folder_path, file_name)
        new_file_path = os.path.join(folder_path, new_file_name)
        os.rename(old_file_path, new_file_path)
        print(f"Renamed: {file_name} to {new_file_name}")
