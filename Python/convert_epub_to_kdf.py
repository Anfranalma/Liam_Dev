import subprocess
import os

def epub_to_kpf(epub_path, output_path):
    kindlegen_path = r"C:\Users\User\AppData\Local\Amazon\Kindle Previewer 3\lib\fc\bin\kindlegen.exe"  # Replace with the actual path to Kindle Previewer executable
    epub_filename = os.path.splitext(os.path.basename(epub_path))[0]
    output_file = epub_filename + ".kpf"
    command = f'"{kindlegen_path}" -dont_append_source "{epub_path}" -o "{output_file}"'
    subprocess.run(command, shell=True, cwd=output_directory)

# Specify the directory path containing EPUB files
directory_path = r"C:\Users\User\Documents\Literatura"

# Specify the output directory for KPF files
output_directory = r"C:\Users\User\Documents\Literatura"

# Create the output directory if it doesn't exist
os.makedirs(output_directory, exist_ok=True)

# Process each EPUB file in the directory
for filename in os.listdir(directory_path):
    if filename.endswith(".epub"):
        epub_file = os.path.join(directory_path, filename)
        epub_to_kpf(epub_file, output_directory)