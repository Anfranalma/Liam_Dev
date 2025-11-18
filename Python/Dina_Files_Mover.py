import os
import shutil

def move_files_with_extension(root_folder,target_folder,extension):
    if not os.path.exists(target_folder):
        os.makedir(target_folder)
        
    for dirpath, dirnames, filenames in os.walk(root_folder):
        for file in filenames:
            if file.endswith(extension):
                source_path = os.path.join(dirpath,file)
                destination_path = os.path.join(target_folder)
                
                shutil.move(source_path, destination_path)
                print(f"Moved: {source_path} -> {destination_path}")
                
root_folder=r"C:\Users\Manfariel\Downloads\ROMS PS3\Drakengard_3"
target_folder = r"C:\Users\Manfariel\Downloads\rpcs3-v0.0.34-17352-efc9ae98_win64\dev_hdd0\home\00000001\exdata"
extension = '.rap'

move_files_with_extension(root_folder, target_folder, extension)