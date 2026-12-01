"""Pets Complain: One Line, One Laugh -- entry pengganti.

Tiga varian kandidat (ditulis dari nol di sesi ini) dan analisisnya
terhadap 5 kriteria juri, berurutan dari yang paling penting:

Kriteria juri:
  1. Satu baris keluhan hewan peliharaan (kucing/anjing) tentang
     manusianya, dalam suara hewan itu sendiri.
  2. Ketawa di bacaan pertama; ada joke beneran, bukan sekadar
     observasi hangat.
  3. Terdengar seperti hari tertentu dari hewan itu, dibangun dari
     keluhan-keluhan kecil kehidupan hewan peliharaan.
  4. Satu baris padat, tidak butuh setup, tanpa filler.
  5. Sudut pandang SEGAR -- bukan klise jalan-jalan, makan malam,
     atau vacuum.

VARIAN A (kucing, laptop) -- TERPILIH:
  "He pets the laptop for hours and calls it work. I sit on it once and I'm the problem."
  - Humor: punchline "I'm the problem" membalik tuduhan manusia ke
    kucing; ketidakadilan yang absurd dan langsung terasa.
  - Kesegaran/orisinalitas: premis laptop sebagai saingan kasih
    sayang, bukan klise jalan/makan/vacuum; belum pernah dipakai
    entry lama (lempar bola) maupun klise kotak/kasur/gelas.
  - Kecocokan tema: murni suara kucing yang iri pada benda mati
    yang dibelai tuannya berjam-jam; keluhan kecil yang sangat
    kucing.
  - Kesan pandangan pertama: kontras "for hours" vs "once"
    langsung terbaca; ketawa datang dari kalimat kedua yang pendek.
  - Kepadatan: satu kalimat majemuk, tanpa setup, 85 karakter.

VARIAN B (anjing, mandi):
  "He calls it a bath. I call it getting kidnapped, soaped, and towel-dried by a man in shorts."
  - Humor: "kidnapped" melebih-lebihkan mandi jadi kejahatan;
    lucu, tapi daftar tiga kata ("kidnapped, soaped, towel-dried")
    agak ramai untuk satu baris.
  - Kesegaran/orisinalitas: premis mandi cukup segar dan beda
    dari entry lama, tapi sudut "mandi itu penyiksaan" sudah
    lumayan umum di humor anjing.
  - Kecocokan tema: suara anjing yang protes, hari mandi yang
    spesifik; kuat di kriteria 3.
  - Kesan pandangan pertama: pembuka "He calls it a bath"
    bagus, tapi punchline tersebar, tidak secepat varian A.
  - Kepadatan: 93 karakter, masih padat, tapi ritmenya lebih
    lambat karena tiga kata kerja berurutan.

VARIAN C (kucing, kamera HP):
  "She wakes me up to photograph me sleeping, then says I look grumpy in the photo."
  - Humor: lingkaran logika yang absurd -- dibangunkan demi foto
    tidur, lalu disalahkan karena tampak kesal; ironinya tajam.
  - Kesegaran/orisinalitas: premis kamera HP segar dan spesifik
    zaman sekarang; beda total dari entry lama dan klise yang
    dihindari.
  - Kecocokan tema: sangat kucing -- tidur adalah pekerjaan
    utama kucing, dan manusia mengganggunya demi konten.
  - Kesan pandangan pertama: bagus, tapi butuh sedetik lebih
    lama untuk menangkap ironinya dibanding varian A.
  - Kepadatan: 80 karakter, satu kalimat, tanpa filler.

ALASAN PEMILIHAN VARIAN A:
  Varian A menang di kriteria terpenting -- ketawa di bacaan
  pertama. Kontras "for hours" lawan "once" membuat ketidakadilan
  langsung terasa, dan punchline "I'm the problem" singkat,
  tajam, dan mudah diingat. Premisnya paling orisinal di antara
  ketiganya (laptop sebagai saingan yang dibelai, bukan sekadar
  benda yang dipakai), paling khas hari seekor kucing tertentu
  yang duduk di keyboard demi perhatian, dan paling padat tanpa
  filler. Varian C ironinya bagus tapi punchline-nya lebih
  lambat; varian B lucu tapi premis mandi kurang segar dan
  ritmenya lebih ramai. Satu hal lagi yang membuat A unggul:
  keluhannya terasa seperti satu hari yang nyata -- kucing yang
  setiap sore menonton tuannya membelai laptop, lalu mencoba
  sekali dan langsung ditegur -- bukan sekadar lelucon tentang
  kucing pada umumnya.
"""

import os
import sys

SELECTED_LINE = (
    "He pets the laptop for hours and calls it work. "
    "I sit on it once and I'm the problem."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 140


def main() -> int:
    line = SELECTED_LINE

    # Validasi gate: 1-140 karakter, satu baris, bukan kosong,
    # tanpa spasi tepi.
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        print(
            f"error: line is {len(line)} chars, must be "
            f"{MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        return 1

    data = line.encode("utf-8")

    # Tulis bytes ke OUTPUT_PATH.
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    # chmod 0644 hanya pada file, bukan direktori.
    os.chmod(OUTPUT_PATH, 0o644)

    # Cek round-trip: baca kembali, harus byte-identik.
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    if back != data:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, {len(line)} chars")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
