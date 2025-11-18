from rembg import remove
from PIL import Image

input_path ='C:\Users\albaneza\OneDrive - FONDACTION (CSN)\Documents\LabFondaction\images.jpg'
output_path ='C:\Users\albaneza\OneDrive - FONDACTION (CSN)\Documents\LabFondaction\images2.jpg'

inp = Image.open(input_path)
output = remove(inp)
output.save(output_path)