# Praktikum Teori Graf — Kelompok 15

Repository ini berisi implementasi program Python untuk tugas praktikum Teori Graf. Terdapat dua program, yaitu pencarian *Longest Increasing Subsequence* dan pencarian rute *Knight's Tour* pada papan catur 8 × 8.

## Persyaratan

- Python 3.
- Terminal atau Command Prompt.
- Tidak memerlukan library tambahan karena program menggunakan modul bawaan Python.

## Daftar Program

| File | Deskripsi |
|---|---|
| `TG02.py` | Mencari *Longest Increasing Subsequence* (LIS) menggunakan algoritma Tree, Dynamic Programming, dan Binary Search. |
| `TG03.py` | Mencari rute Knight's Tour, yaitu rute langkah kuda yang mengunjungi seluruh 64 kotak papan catur. |

## 1. Menjalankan Program TG02 — Longest Increasing Subsequence

### Cara menjalankan

Buka terminal pada folder repository, kemudian jalankan:

```bash
python TG02.py
```

Pada Windows, apabila perintah `python` tidak dikenali, gunakan:

```bash
py TG02.py
```

### Input dan langkah penggunaan

1. Pada menu awal, masukkan `1` untuk memilih **Input manual**.
2. Masukkan deret angka. Angka dapat dipisahkan menggunakan spasi atau koma. Contoh:

   ```text
   10 9 2 5 3 7 101 18
   ```

3. Tentukan jenis subsequence melalui pertanyaan **Strictly increasing?**:
   - Masukkan `y` jika setiap elemen berikutnya harus lebih besar dari elemen sebelumnya (`<` dalam pemeriksaan transisi).
   - Masukkan `n` jika nilai yang sama diperbolehkan, sehingga subsequence bersifat *non-decreasing* (`<=`).
4. Pilih algoritma yang ingin dijalankan:
   - `1` — Tree.
   - `2` — Dynamic Programming.
   - `3` — Binary Search.
   - `4` — Semua algoritma untuk perbandingan.
5. Jawab pertanyaan tambahan sesuai algoritma yang dipilih, seperti menampilkan struktur tree, seluruh LIS terpanjang, tabel DP, dan menyimpan hasil.
6. Untuk kembali ke menu utama, jalankan pilihan input lagi. Masukkan `0` pada menu utama untuk keluar.

### Output

Program menampilkan deret input dan mode pencarian, kemudian hasil sesuai algoritma yang dipilih, meliputi:

- Panjang LIS dan salah satu subsequence yang ditemukan.
- Waktu eksekusi setiap algoritma.
- Informasi jumlah vertex, edge, dan path pada algoritma Tree.
- Tabel nilai DP apabila diminta.
- Semua LIS terpanjang apabila diminta pada algoritma Tree.

Subsequence yang ditampilkan oleh tiap algoritma dapat berbeda karena LIS tidak selalu unik. Namun, panjang LIS yang dihasilkan seharusnya sama.

**Catatan batas pemrosesan:** algoritma Tree dilewati jika jumlah elemen lebih dari 18 karena ukuran tree dapat berkembang sangat besar. Dynamic Programming dilewati jika jumlah elemen lebih dari 5.000. Tabel DP hanya ditampilkan jika jumlah elemen tidak lebih dari 25.

Jika memilih untuk menyimpan hasil, program membuat folder `output` (jika belum ada) dan menyimpan ringkasan hasil ke:

```text
output/hasil_lis.txt
```

## 2. Menjalankan Program TG03 — Knight's Tour

### Cara menjalankan

Buka terminal pada folder repository, kemudian jalankan:

```bash
python TG03.py
```

Pada Windows, apabila perintah `python` tidak dikenali, gunakan:

```bash
py TG03.py
```

### Input dan langkah penggunaan

1. Masukkan nomor **baris** posisi awal kuda, berupa bilangan bulat `1` sampai `8`.
2. Masukkan nomor **kolom** posisi awal kuda, berupa bilangan bulat `1` sampai `8`. Kolom `1` sampai `8` berkorespondensi dengan `A` sampai `H` pada notasi papan catur.
3. Pilih jenis tur:
   - `1` — **Open tour**: kuda mengunjungi seluruh 64 kotak dan berakhir di kotak terakhir tanpa harus kembali ke kotak awal.
   - `2` — **Closed tour**: kuda mengunjungi seluruh 64 kotak dan dari kotak terakhir dapat kembali ke kotak awal dalam satu langkah kuda.
4. Tunggu program mencari rute.

Contoh input untuk memulai dari kotak A1 dan mencari open tour:

```text
Baris (1-8): 1
Kolom (1-8): 1
Pilih jenis tur (1/2): 1
```

### Output

Jika rute ditemukan, program menampilkan:

- Papan catur 8 × 8 dengan angka `01` sampai `64` yang menunjukkan urutan kunjungan setiap kotak.
- Daftar rute dalam notasi kolom dan baris, misalnya `A1 -> B3 -> ...`.
- Keterangan apakah rute merupakan open tour atau closed tour.

Pada closed tour, kotak awal juga dicantumkan kembali di akhir daftar rute. Program melakukan pencarian dengan batas maksimal 10.000 percobaan. Jika rute tidak ditemukan dalam batas percobaan tersebut, program menampilkan pesan bahwa rute tidak ditemukan.

## Struktur Repository

```text
praktikum-tegraf-group15/
├── README.md
├── TG02.py
└── TG03.py
```

## Catatan

Jalankan perintah dari direktori repository agar folder dan file output program TG02 tersimpan di lokasi yang mudah ditemukan.
