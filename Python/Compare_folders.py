import os
import filecmp

def compare_folders(folder1, folder2):
    """
    Compare two folders and return differences in files and subdirectories.
    """
    # Compare the directories
    comparison = filecmp.dircmp(folder1, folder2)
    
    # Files only in folder1
    print(f"Files only in {folder1}: {comparison.left_only}")
    # Files only in folder2
    print(f"Files only in {folder2}: {comparison.right_only}")
    # Files that differ between the two folders
    print(f"Files that differ: {comparison.diff_files}")
    # Subdirectories that differ
    print(f"Subdirectories that differ: {comparison.subdirs.keys()}")
    
    # Recursively compare subdirectories
    for sub_dir in comparison.common_dirs:
        print(f"\nComparing subdirectory: {sub_dir}")
        compare_folders(
            os.path.join(folder1, sub_dir),
            os.path.join(folder2, sub_dir)
        )

if __name__ == "__main__":
    # Example usage
    folder1 = input("Enter the path to the first folder: ")
    folder2 = input("Enter the path to the second folder: ")
    
    if os.path.exists(folder1) and os.path.exists(folder2):
        compare_folders(folder1, folder2)
    else:
        print("One or both of the folder paths do not exist.")
