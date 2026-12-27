# Class Buku
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    # Method untuk menampilkan informasi buku
    def info(self):
        return f"Judul: {self.judul}, Penulis: {self.penulis}, Tahun: {self.tahun}"


# List yang berisi 5 objek buku
daftar_buku = [
    Buku("Laut Bercerita", "Leila S. Chudori", 2017),
    Buku("Cantik Itu Luka", "Eka Kurniawan", 2002),
    Buku("Pulang", "Leila S. Chudori", 2012),
    Buku("Perahu Kertas", "Dee Lestari", 2009),
    Buku("Ronggeng Dukuh Paruk", "Ahmad Tohari", 1982)
]


# Fungsi mencari buku berdasarkan penulis
def cari_buku(daftar_buku, nama_penulis):
    hasil = []

    for buku in daftar_buku:
        if buku.penulis.lower() == nama_penulis.lower():
            hasil.append(buku)

    return hasil


# Menampilkan seluruh daftar buku
print("=== Daftar Buku ===")
for buku in daftar_buku:
    print(buku.info())

# Mencari buku berdasarkan penulis
print("\n=== Hasil Pencarian Buku ===")
nama_penulis = input("Masukkan nama penulis: ")

hasil_pencarian = cari_buku(daftar_buku, nama_penulis)

if hasil_pencarian:
    for buku in hasil_pencarian:
        print(buku.info())
else:
    print("Buku dari penulis tersebut tidak ditemukan.")
    