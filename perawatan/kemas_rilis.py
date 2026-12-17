#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""kemas_rilis.py — pengemas rilis otomatis [perawatan, 2026-12-18].

Dipakai:  python perawatan/kemas_rilis.py [--skip-uji]

Urutan kerja [5 langkah, auditer]:
1. GERBANG UJI [8 gerbang] : `python run_all.py --uji` bila run_all.py
   mendukung --uji; jika tidak -> `python alat/uji_semua_tahap.py`
   [tahap1-7 + e2e = 8 baterai]. Gagal = berhenti, tidak mengemas.
   --skip-uji melewati langkah ini [untuk CI yang sudah menguji terpisah].
2. BUILD wheel + sdist      : `python -m build` -> dist/*.whl + dist/*.tar.gz.
3. ARSIP DATA lite & full   : dari manifest_data.json
   - frasa-data-lite-v1.0.0.zip : seluruh berkas tier 'lite' + manifest_data.json
     + LICENSE [100% permissive]
   - frasa-data-full-v1.0.0.zip: SELURUH berkas di manifest [lite ∪ full] +
     manifest_data.json + LICENSE [menyertakan CC BY-SA]
   Versi arsip data (1.0.0) independen dari versi paket di pyproject.
   SHA256 tiap berkas diverifikasi ulang terhadap manifest sebelum dikemas.
4. SHA256SUMS.txt           : checksum seluruh aset di dist/ [format sha256sum].
5. RELEASE_NOTES.md         : statistik dari manifest + lisensi dual-tier.

Keluaran: dist/ berisi wheel + sdist + 2 zip data + SHA256SUMS.txt +
RELEASE_NOTES.md. Tidak mengunggah ke mana pun.
"""
import argparse
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import zipfile

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(R, "dist")
MANIFEST = os.path.join(R, "manifest_data.json")
VERSI_DATA = "1.0.0"


def ukuran(n):
    """752 -> '752 B', 12345 -> '12,1 KB'."""
    if n < 1024:
        return "%d B" % n
    for satuan in ("KB", "MB", "GB"):
        n /= 1024.0
        if n < 1024:
            return "%.1f %s" % (n, satuan)
    return "%.1f TB" % n


def sha256_berkas(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def versi_paket():
    """Versi dari pyproject.toml [untuk catatan rilis]."""
    with io.open(os.path.join(R, "pyproject.toml"), encoding="utf-8") as f:
        m = re.search(r'^version\s*=\s*"([^"]+)"', f.read(), re.M)
    return m.group(1) if m else "unknown"


def langkah1_gerbang_uji():
    run_all = os.path.join(R, "run_all.py")
    dengan_uji = False
    if os.path.exists(run_all):
        with io.open(run_all, encoding="utf-8", errors="ignore") as f:
            dengan_uji = "--uji" in f.read()
    if dengan_uji:
        perintah = [sys.executable, "run_all.py", "--uji"]
    else:
        perintah = [sys.executable, os.path.join("alat", "uji_semua_tahap.py")]
    print("[1/5] GERBANG UJI [8 gerbang]: %s" % " ".join(perintah))
    rc = subprocess.call(perintah, cwd=R)
    if rc != 0:
        sys.exit("GERBANG UJI GAGAL (exit %d) — rilis dibatalkan." % rc)
    print("[1/5] 8 gerbang hijau.")


def langkah2_build():
    print("[2/5] BUILD wheel + sdist: python -m build")
    try:
        import build  # noqa: F401  [cek dulu, pesan lebih ramah]
    except ImportError:
        sys.exit("`build` belum terpasang — jalankan: python -m pip install build")
    rc = subprocess.call([sys.executable, "-m", "build"], cwd=R)
    if rc != 0:
        sys.exit("BUILD GAGAL (exit %d) — rilis dibatalkan." % rc)


def langkah3_arsip_data(manifest):
    os.makedirs(DIST, exist_ok=True)
    berkas = manifest["berkas"]
    tier_lite = [b for b in berkas if b.get("tier") == "lite"]
    paket = [("lite", tier_lite), ("full", berkas)]
    for nama, daftar in paket:
        zip_path = os.path.join(DIST, "frasa-data-%s-v%s.zip" % (nama, VERSI_DATA))
        print("[3/5] ARSIP %s: %s [%d berkas data]" %
              (nama.upper(), os.path.basename(zip_path), len(daftar)))
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for entri in daftar:
                src = os.path.join(R, entri["path"].replace("/", os.sep))
                if not os.path.exists(src):
                    sys.exit("MANIFEST RUSAK: %s tidak ada di disk." % entri["path"])
                if sha256_berkas(src) != entri["sha256"]:
                    sys.exit("SHA256 MISMATCH: %s tidak cocok manifest." % entri["path"])
                z.write(src, entri["path"])
            z.write(MANIFEST, "manifest_data.json")
            z.write(os.path.join(R, "LICENSE"), "LICENSE")


def langkah4_sha256sums():
    """Checksum seluruh aset dist/ kecuali SHA256SUMS.txt itu sendiri."""
    baris = []
    for nama in sorted(os.listdir(DIST)):
        if nama in ("SHA256SUMS.txt", "RELEASE_NOTES.md") or not os.path.isfile(
                os.path.join(DIST, nama)):
            continue
        baris.append("%s  %s" % (sha256_berkas(os.path.join(DIST, nama)), nama))
    with io.open(os.path.join(DIST, "SHA256SUMS.txt"), "w", encoding="utf-8",
                 newline="\n") as f:
        f.write("\n".join(baris) + "\n")
    print("[4/5] SHA256SUMS.txt: %d aset." % len(baris))


def langkah5_release_notes(manifest):
    berkas = manifest["berkas"]
    meta = manifest.get("_meta", {})
    kebijakan = meta.get("kebijakan", {})

    def statistik(daftar):
        return (len(daftar), sum(b["ukuran"] for b in daftar),
                len({b["path"].split("/")[0] for b in daftar}))

    lite = [b for b in berkas if b.get("tier") == "lite"]
    nl, ul, dl = statistik(lite)
    nf, uf, df = statistik(berkas)
    lisensi = {}
    for b in berkas:
        lisensi[b.get("lisensi", "?")] = lisensi.get(b.get("lisensi", "?"), 0) + 1
    baris_lis = "\n".join("  - %s : %d berkas" % (k, v)
                          for k, v in sorted(lisensi.items(), key=lambda x: -x[1]))
    isi = """# Rilis frasa-romanisasi v{vp} [data v{vd}]

Dibangun otomatis oleh `perawatan/kemas_rilis.py`.

## Aset

| Aset | Isi |
| --- | --- |
| `frasa_romanisasi-{vp}-py3-none-any.whl` | paket `frasa` (mesin/) — kode Apache-2.0 |
| `frasa_romanisasi-{vp}.tar.gz` | sdist |
| `frasa-data-lite-v{vd}.zip` | data lite + manifest_data.json + LICENSE |
| `frasa-data-full-v{vd}.zip` | data full + manifest_data.json + LICENSE |
| `SHA256SUMS.txt` | checksum seluruh aset |

## Statistik data [dari manifest_data.json, {nb} berkas]

| Tier | Berkas | Ukuran | Dir. teratas |
| --- | --- | --- | --- |
| lite | {nl} | {ul} | {dl} |
| full [seluruh] | {nf} | {uf} | {df} |

## Lisensi dual-tier

- KODE (mesin/runner/alat) = Apache-2.0 murni.
- DATA LITE = 100% permissive: {kl}
- DATA FULL = {kf}

Sebaran lisensi berkas data:

{baris_lis}

Syarat pemakaian: ikuti LICENSE + label lisensi per berkas di manifest_data.json.
Arsip FULL memuat turunan CC BY-SA — sah komersial dengan atribusi + ShareAlike
untuk data kamus termodifikasi.
""".format(vp=versi_paket(), vd=VERSI_DATA, nb=len(berkas), nl=nl, ul=ukuran(ul),
           dl=dl, nf=nf, uf=ukuran(uf), df=df,
           kl=kebijakan.get("data_lite", "-"), kf=kebijakan.get("data_full", "-"),
           baris_lis=baris_lis)
    with io.open(os.path.join(DIST, "RELEASE_NOTES.md"), "w", encoding="utf-8",
                 newline="\n") as f:
        f.write(isi)
    print("[5/5] RELEASE_NOTES.md ditulis.")


def main():
    ap = argparse.ArgumentParser(description="Kemas rilis frasa-romanisasi ke dist/.")
    ap.add_argument("--skip-uji", action="store_true",
                    help="lewati 8 gerbang uji [untuk CI]")
    args = ap.parse_args()

    with io.open(MANIFEST, encoding="utf-8") as f:
        manifest = json.load(f)

    if args.skip_uji:
        print("[1/5] GERBANG UJI dilewati [--skip-uji].")
    else:
        langkah1_gerbang_uji()
    langkah2_build()
    langkah3_arsip_data(manifest)
    langkah4_sha256sums()
    langkah5_release_notes(manifest)

    print("\n=== ASET dist/ ===")
    total = 0
    for nama in sorted(os.listdir(DIST)):
        p = os.path.join(DIST, nama)
        if os.path.isfile(p):
            total += os.path.getsize(p)
            print("  %-42s %10s" % (nama, ukuran(os.path.getsize(p))))
    print("  TOTAL: %d aset, %s" % (len([n for n in os.listdir(DIST)
                                         if os.path.isfile(os.path.join(DIST, n))]),
                                   ukuran(total)))


if __name__ == "__main__":
    main()
