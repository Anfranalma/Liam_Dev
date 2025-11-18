import re
from collections import Counter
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
            if not line.startswith('---->'):
                unique_lines.append(line)
            prev_line = line

# Count the occurrences of each word in the unique lines
word_counter = Counter(re.findall(r'\b\w+\b', ' '.join(unique_lines)))

# Get the most common words and their counts
most_common_words = word_counter.most_common()

# Determine the most common word category
most_common_category = most_common_words[0][0]

# Categorize the lines and add the respective category in parentheses
categorized_lines = []
for line in unique_lines:
    if not line.startswith('---->'):
        categorized_line = f"{line} ({most_common_category})"
    else:
        categorized_line = line
    categorized_lines.append(categorized_line)

# Write the categorized lines back to the file
with open(file_path, 'w') as file:
    file.writelines('\n'.join(categorized_lines))
