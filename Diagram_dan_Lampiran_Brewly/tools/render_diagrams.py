"""Merender semua file .puml di docs/srs/diagrams menjadi PNG lewat Kroki.

Dipakai supaya diagram bisa dibuat ulang setelah diedit:
    python docs/srs/tools/render_diagrams.py            # hanya yang belum ada
    python docs/srs/tools/render_diagrams.py --force    # render ulang semua

Kroki menerima PlantUML terkompresi (deflate + base64 URL-safe) pada path URL,
jadi tidak perlu Java/Graphviz terpasang di komputer ini.

Catatan: konsol Windows memakai cp1252, sedangkan pesan error Kroki bisa memuat
karakter di luar itu. Semua keluaran karena itu dialihkan ke berkas log UTF-8
dan hanya ringkasan ASCII yang dicetak, supaya skrip tidak berhenti di tengah.
"""

import base64
import pathlib
import struct
import sys
import urllib.error
import urllib.request
import zlib

BASE = pathlib.Path(__file__).resolve().parents[1]
DIAGRAM = BASE / "diagrams"
OUTPUT = DIAGRAM / "png"
LOG = BASE / "diagrams" / "render-log.txt"
KROKI = "https://kroki.io/plantuml/png/"

catatan = []


def encode(teks: str) -> str:
    return base64.urlsafe_b64encode(zlib.compress(teks.encode("utf-8"), 9)).decode("ascii")


def ukuran_png(data: bytes):
    """Membaca lebar/tinggi dari header IHDR PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    lebar, tinggi = struct.unpack(">II", data[16:24])
    return lebar, tinggi


def render(sumber: pathlib.Path, tujuan: pathlib.Path) -> str:
    isi = sumber.read_text(encoding="utf-8")
    url = KROKI + encode(isi)

    # Kroki berada di belakang Cloudflare; tanpa User-Agent wajar permintaan
    # dijawab 403 "error code: 1010" sebelum sampai ke server render.
    permintaan = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) brewly-srs/1.0",
            "Accept": "image/png",
        },
    )

    try:
        with urllib.request.urlopen(permintaan, timeout=120) as respons:
            data = respons.read()
    except urllib.error.HTTPError as galat:
        pesan = galat.read().decode("utf-8", errors="replace")[:800]
        catatan.append(f"--- {sumber.name} HTTP {galat.code}\n{pesan}\n")
        return f"GAGAL  {sumber.name}: HTTP {galat.code} (lihat render-log.txt)"
    except Exception as galat:  # jaringan / timeout
        catatan.append(f"--- {sumber.name} ERROR\n{galat}\n")
        return f"GAGAL  {sumber.name}: {type(galat).__name__}"

    tujuan.write_bytes(data)
    ukuran = ukuran_png(data)
    if ukuran is None:
        catatan.append(f"--- {sumber.name}: respons bukan PNG\n")
        return f"GAGAL  {sumber.name}: bukan PNG"

    lebar, tinggi = ukuran
    return f"OK     {sumber.name:34s} {lebar}x{tinggi}  rasio {lebar / tinggi:.2f}"


def main() -> int:
    paksa = "--force" in sys.argv
    OUTPUT.mkdir(parents=True, exist_ok=True)
    berkas = sorted(DIAGRAM.glob("*.puml"))

    if not berkas:
        print(f"Tidak ada file .puml di {DIAGRAM}")
        return 1

    gagal = 0
    dilewati = 0

    for sumber in berkas:
        tujuan = OUTPUT / (sumber.stem + ".png")

        if not paksa and tujuan.exists() and tujuan.stat().st_mtime >= sumber.stat().st_mtime:
            dilewati += 1
            continue

        hasil = render(sumber, tujuan)
        print(hasil)
        if hasil.startswith("GAGAL"):
            gagal += 1

    LOG.write_text("\n".join(catatan) if catatan else "Tidak ada error.\n", encoding="utf-8")
    print(f"\n{len(berkas) - gagal - dilewati} dirender, {dilewati} dilewati, {gagal} gagal.")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
