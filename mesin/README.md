# mesin/ — inti mesin FRASA

Modul inti: `terjemahan.py` (kaskade lookup + WSD + reorder) · `romanisasi.py` · `gaya_santai.py` · `lemmatizer.py` · `common.py` · `fetch_data.py`.

## Parameter & lingkungan

| Parameter / env | Nilai | Default | Efek |
|---|---|---|---|
| `gaya=` (parameter `terjemahkan()`) | `baku` \| `santai` \| `gaul` | `baku` | Register gaya output: baku (formal), santai (peluluhan `membeli→beli`), gaul (penguat `enak banget`, partikel pragmatik `ね→ya`, `หน่อย→dong`) |
| `FRASA_GAYA` (env) | `baku` \| `santai` \| `gaul` | `baku` | Fallback register bila `gaya=` tidak diberikan; parameter `gaya=` menang atas env |
| `FRASA_CEPAT` (env) | `1` \| `0` | `1` | **Kill-switch bundle baca-cepat**. `FRASA_CEPAT=0` mematikan preferensi bundle pickle (kompilasi `perawatan/kompilasi_cepat.py`) dan memaksa jalur sumber — dipakai compiler & uji keidentikan output |
| `FRASA_WSD` (env) | `1` \| `0` | `1` (ON sejak 2026-12-18) | `FRASA_WSD=0` mematikan WSD kolokasi PMI (fallback `_paling_lazim`); dipakai untuk A/B WSD PMI |
| `TERJEMAH_ONLINE` (env) | `1` \| `0` | **`0` (OFF)** | Produk murni offline; fallback daring hanya opt-in dengan `TERJEMAH_ONLINE=1` |

Catatan:
- CLI `--gaya` (bila tersedia) setara parameter `gaya=`.
- Bundle baca-cepat hanya diberi preferensi bila ada & tidak basi; bila absen/basi, mesin otomatis fallback ke jalur sumber (cold-start ~24,7 dtk vs ~4,17 dtk dengan bundle). Output bundle terbukti byte-identik dengan jalur sumber (15/15 uji).
- WSD PMI default ON dengan ambang tuning 2026-12-18; `FRASA_WSD=0` adalah jalur A/B tanpa WSD.
