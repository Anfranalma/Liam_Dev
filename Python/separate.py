import re
import Levenshtein

file_path = '/mnt/c/Users/User/Desktop/real_python.txt'  # Replace with the actual file path

with open(file_path, 'r') as file:
    lines = file.readlines()

# Remove lines with minor differences while preserving the order
unique_lines = []
prev_line = None
for line in lines:
    line = line.strip()
    if line:
        if prev_line is None or Levenshtein.distance(line, prev_line) > 2:
            if re.match(r'^\w{3} \d{2}, \d{4}', line) or re.search(r'\b(basics|intermediate|advance)\b', line.lower()):
                line = '----> ' + line
            unique_lines.append(line)
            prev_line = line

# Write the unique lines back to the file
with open(file_path, 'w') as file:
    file.writelines('\n'.join(unique_lines))
