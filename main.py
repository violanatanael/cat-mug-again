import os
import shutil

# The spill forms an arrow pointing at the cat.
# The cat, droplet on its chin, still pleads innocent.
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "picture.jpg"), "/output/entry.png")
os.chmod("/output/entry.png", 0o644)
