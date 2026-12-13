# -*- coding: utf-8 -*-
"""Sapu cache __pycache__/*.pyc [file tak ter-track, dibangun ulang Python]."""
import os
n_file = n_dir = 0
for root, dirs, files in os.walk("."):
    if ".git" in root.split(os.sep):
        continue
    if os.path.basename(root) != "__pycache__":
        continue
    for f in files:
        os.unlink(os.path.join(root, f))
        n_file += 1
    if not os.listdir(root):
        os.rmdir(root)
        n_dir += 1
print("pycache: %d file .pyc dihapus, %d direktori dilepas" % (n_file, n_dir))
