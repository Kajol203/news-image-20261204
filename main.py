#!/usr/bin/env python3
import shutil
import os

os.makedirs("/output", exist_ok=True)
shutil.copy("entry.png.jpg", "/output/entry.png")
