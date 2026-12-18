# -*- coding: utf-8 -*-
"""Peluncur distilasi_opus.py — isi di laboratorium/bangun/distilasi/.

Ditulis terpisah supaya perintah tugas
`python laboratorium/bangun/distilasi_opus.py` tetap berlaku.
"""
import os
import sys
import runpy

sys.argv[0] = os.path.abspath(__file__)
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "distilasi", "distilasi_opus.py"), run_name="__main__")
