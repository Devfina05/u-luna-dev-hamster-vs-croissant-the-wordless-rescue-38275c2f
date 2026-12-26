import os
import shutil

# The wordless rescue: a tiny hamster in a red scarf hauling a giant
# croissant across the kitchen counter by rope, crumbs trailing behind.
source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
shutil.copyfile(source, os.path.join(output_directory, "entry.png"))
