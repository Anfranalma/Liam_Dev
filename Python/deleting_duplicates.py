file_path = '/mnt/c/Users/User/Desktop/real_python.txt'  # Replace with the actual file path

with open(file_path, 'r') as file:
    lines = file.readlines()

# Remove duplicate lines while preserving the order
unique_lines = list(dict.fromkeys(lines))

# Write the unique lines back to the file
with open(file_path, 'w') as file:
    file.writelines(unique_lines)