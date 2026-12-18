# -*- coding: utf-8 -*-
"""unduh_guru_opus.py — pramuat semua model guru OPUS-MT ke cache HF lokal."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "mesin"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "mesin"))
import guru_opus
ok = guru_opus.unduh_semua()
print("unduh selesai:", ok)
