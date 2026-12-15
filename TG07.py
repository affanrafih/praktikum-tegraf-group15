"""Mencari rute Knight's Tour pada papan catur 8 x 8."""

import random

UKURAN_PAPAN = 8
JUMLAH_PERCOBAAN = 10000
LANGKAH_KUDA = (
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2), (1, 2),
    (2, -1), (2, 1),
)
KOLOM = "ABCDEFGH"


def langkah_valid(posisi, ukuran=UKURAN_PAPAN):
    """Menghasilkan semua kotak yang dapat dicapai kuda dari posisi."""
    baris, kolom = posisi
    for delta_baris, delta_kolom in LANGKAH_KUDA:
        tujuan = (baris + delta_baris, kolom + delta_kolom)
        if 0 <= tujuan[0] < ukuran and 0 <= tujuan[1] < ukuran:
            yield tujuan


def cari_tur(posisi_awal, closed_tour=False):
    """Mengembalikan rute Knight's Tour atau None jika tidak ditemukan."""
    seed = (
        posisi_awal[0] * UKURAN_PAPAN + posisi_awal[1]
    ) * 2 + int(closed_tour)
    generator = random.Random(seed)

    for _ in range(JUMLAH_PERCOBAAN):
        rute = [posisi_awal]
        dikunjungi = {posisi_awal}

        while len(rute) < UKURAN_PAPAN * UKURAN_PAPAN:
            kandidat = [
                tujuan for tujuan in langkah_valid(rute[-1])
                if tujuan not in dikunjungi
            ]
            if not kandidat:
                break

            # Warnsdorff memilih kotak dengan pilihan lanjutan paling sedikit.
            derajat = {
                tujuan: sum(
                    tetangga not in dikunjungi
                    for tetangga in langkah_valid(tujuan)
                )
                for tujuan in kandidat
            }
            derajat_minimum = min(derajat.values())
            pilihan_terbaik = [
                tujuan for tujuan in kandidat
                if derajat[tujuan] == derajat_minimum
            ]
            tujuan = generator.choice(pilihan_terbaik)
            rute.append(tujuan)
            dikunjungi.add(tujuan)

        if len(rute) == UKURAN_PAPAN * UKURAN_PAPAN and (
            not closed_tour or posisi_awal in langkah_valid(rute[-1])
        ):
            return rute

    return None


def tampilkan_rute(rute, closed_tour=False):
    """Menampilkan nomor urutan pada papan dan daftar kotak yang dilalui."""
    papan = [[0] * UKURAN_PAPAN for _ in range(UKURAN_PAPAN)]
    for nomor, (baris, kolom) in enumerate(rute, start=1):
        papan[baris][kolom] = nomor

    print("\nPapan (angka menunjukkan urutan kunjungan):")
    print("    " + " ".join(f"{kolom:>2}" for kolom in KOLOM))
    for indeks, baris in enumerate(papan):
        isi_baris = " ".join(f"{angka:02d}" for angka in baris)
        print(f"{indeks + 1:>2}  {isi_baris}")

    notasi = [f"{KOLOM[kolom]}{baris + 1}" for baris, kolom in rute]
    if closed_tour:
        notasi.append(notasi[0])

    print("\nRute perjalanan:")
    print(" -> ".join(notasi))
    if closed_tour:
        print("Tur tertutup: langkah terakhir menyerang kotak awal.")
    else:
        print("Tur terbuka: perjalanan berakhir di kotak terakhir.")


def main():
    print("=== Knight's Tour pada Papan 8 x 8 ===")
    print("Masukkan posisi awal kuda.")

    while True:
        try:
            baris = int(input("Baris (1-8): "))
            kolom = int(input("Kolom (1-8): "))
        except ValueError:
            print("Input harus berupa angka bulat.")
            continue

        if 1 <= baris <= UKURAN_PAPAN and 1 <= kolom <= UKURAN_PAPAN:
            break
        print("Baris dan kolom harus berada pada rentang 1 sampai 8.")

    print("\nJenis tur:")
    print("1. Open tour")
    print("2. Closed tour")
    while True:
        pilihan = input("Pilih jenis tur (1/2): ").strip()
        if pilihan in ("1", "2"):
            break
        print("Pilihan tidak valid. Masukkan 1 atau 2.")

    closed_tour = pilihan == "2"
    posisi_awal = (baris - 1, kolom - 1)
    print("\nSedang mencari rute...")
    rute = cari_tur(posisi_awal, closed_tour)

    if rute is None:
        print("Rute tidak ditemukan untuk pilihan tersebut.")
        return

    tampilkan_rute(rute, closed_tour)


if __name__ == "__main__":
    main()