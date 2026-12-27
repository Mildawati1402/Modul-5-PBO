import tkinter as tk
from tkinter import ttk, messagebox, filedialog


# ==========================================
# 1. CLASS MAHASISWA
# ==========================================
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self):
        return f"{self.nim} - {self.nama} - {self.jurusan} - {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru


# ==========================================
# 2. CLASS APLIKASI GUI
# ==========================================
class AplikasiMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("850x650")

        # Dictionary untuk menyimpan objek mahasiswa (NIM sebagai key)
        self.daftar_mahasiswa = {}

        # ======================================
        # FRAME INPUT
        # ======================================
        frame_input = tk.LabelFrame(
            root, text="Data Mahasiswa", padx=10, pady=10
        )
        frame_input.pack(fill="x", padx=10, pady=10)

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky="w")
        self.entry_nim = tk.Entry(frame_input, width=30)
        self.entry_nim.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Nama:").grid(row=1, column=0, sticky="w")
        self.entry_nama = tk.Entry(frame_input, width=30)
        self.entry_nama.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Jurusan:").grid(row=2, column=0, sticky="w")
        self.entry_jurusan = tk.Entry(frame_input, width=30)
        self.entry_jurusan.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="IPK:").grid(row=3, column=0, sticky="w")
        self.entry_ipk = tk.Entry(frame_input, width=30)
        self.entry_ipk.grid(row=3, column=1, padx=5, pady=5)

        # ======================================
        # FRAME TOMBOL CRUD
        # ======================================
        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=5)

        tk.Button(
            frame_tombol, text="Tambah", command=self.tambah_mahasiswa
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol, text="Update", command=self.update_mahasiswa
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol, text="Hapus", command=self.hapus_mahasiswa
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol, text="Tampilkan Semua", command=self.tampilkan_semua
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol, text="Ekspor Data", command=self.ekspor_data
        ).pack(side="left", padx=5)

        # ======================================
        # FRAME PENCARIAN & FILTER
        # ======================================
        frame_cari_filter = tk.LabelFrame(
            root, text="Pencarian & Filter", padx=10, pady=8
        )
        frame_cari_filter.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_cari_filter, text="Cari (NIM/Nama):").pack(side="left", padx=(0, 5))
        self.entry_cari = tk.Entry(frame_cari_filter, width=22)
        self.entry_cari.pack(side="left", padx=5)

        tk.Button(
            frame_cari_filter, text="Cari", command=self.cari_mahasiswa
        ).pack(side="left", padx=(0, 15))

        tk.Label(frame_cari_filter, text="Filter Jurusan:").pack(side="left", padx=(0, 5))
        self.combo_jurusan = ttk.Combobox(
            frame_cari_filter,
            values=["Semua", "Informatika", "Sistem Informasi", "Teknik Komputer", "Bisnis Digital"],
            state="readonly",
            width=20
        )
        self.combo_jurusan.set("Semua")
        self.combo_jurusan.pack(side="left", padx=5)
        self.combo_jurusan.bind("<<ComboboxSelected>>", lambda event: self.filter_jurusan())

        # ======================================
        # FRAME TABEL TREEVIEW
        # ======================================
        frame_tabel = tk.Frame(root)
        frame_tabel.pack(fill="both", expand=True, padx=10, pady=10)

        kolom = ("NIM", "Nama", "Jurusan", "IPK")
        self.tree = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )

        for kolom_nama in kolom:
            self.tree.heading(kolom_nama, text=kolom_nama)
            self.tree.column(kolom_nama, width=150)

        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            frame_tabel,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.pilih_mahasiswa)

        # ======================================
        # FRAME STATISTIK MAHASISWA
        # ======================================
        frame_statistik = tk.LabelFrame(
            root, text="Statistik Mahasiswa", padx=10, pady=10
        )
        frame_statistik.pack(fill="x", padx=10, pady=5)

        self.label_rata = tk.Label(
            frame_statistik, text="Rata-rata IPK: 0.00"
        )
        self.label_rata.pack(side="left", padx=20)

        self.label_tertinggi = tk.Label(
            frame_statistik, text="IPK Tertinggi: -"
        )
        self.label_tertinggi.pack(side="left", padx=20)

        # Memuat data awal agar tabel langsung bisa diuji
        self._muat_data_awal()

    def _muat_data_awal(self):
        awal = [
            Mahasiswa("2201101", "Galih Rakasiwi", "Informatika", 3.82),
            Mahasiswa("2201102", "Klara Wijaya", "Sistem Informasi", 3.91),
            Mahasiswa("2201103", "Bima Sakti", "Teknik Komputer", 3.55),
            Mahasiswa("2201104", "Nala Paramita", "Bisnis Digital", 3.74),
        ]
        for mhs in awal:
            self.daftar_mahasiswa[mhs.nim] = mhs
        self.tampilkan_semua()

    def bersihkan_input(self):
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_jurusan.delete(0, tk.END)
        self.entry_ipk.delete(0, tk.END)

    def perbarui_statistik(self):
        if not self.daftar_mahasiswa:
            self.label_rata.config(text="Rata-rata IPK: 0.00")
            self.label_tertinggi.config(text="IPK Tertinggi: -")
            return

        semua_mhs = list(self.daftar_mahasiswa.values())
        rata_rata = sum(m.ipk for m in semua_mhs) / len(semua_mhs)
        mhs_tertinggi = max(semua_mhs, key=lambda m: m.ipk)

        self.label_rata.config(text=f"Rata-rata IPK: {rata_rata:.2f}")
        self.label_tertinggi.config(
            text=f"IPK Tertinggi: {mhs_tertinggi.nama} ({mhs_tertinggi.ipk:.2f})"
        )

    def pilih_mahasiswa(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        nilai = self.tree.item(selected[0], "values")
        self.entry_nim.delete(0, tk.END)
        self.entry_nim.insert(0, nilai[0])
        self.entry_nama.delete(0, tk.END)
        self.entry_nama.insert(0, nilai[1])
        self.entry_jurusan.delete(0, tk.END)
        self.entry_jurusan.insert(0, nilai[2])
        self.entry_ipk.delete(0, tk.END)
        self.entry_ipk.insert(0, nilai[3])

    def tambah_mahasiswa(self):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.entry_jurusan.get().strip()
        ipk_input = self.entry_ipk.get().strip()

        if not nim or not nama or not jurusan or not ipk_input:
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return

        try:
            ipk = float(ipk_input)
            if not 0 <= ipk <= 4:
                messagebox.showwarning("Peringatan", "IPK harus antara 0 sampai 4!")
                return
        except ValueError:
            messagebox.showerror("Kesalahan", "IPK harus berupa angka!")
            return

        if nim in self.daftar_mahasiswa:
            messagebox.showwarning("Peringatan", "NIM sudah terdaftar!")
            return

        mahasiswa = Mahasiswa(nim, nama, jurusan, ipk)
        self.daftar_mahasiswa[nim] = mahasiswa

        daftar_jurusan = list(self.combo_jurusan["values"])
        if jurusan not in daftar_jurusan:
            daftar_jurusan.append(jurusan)
            self.combo_jurusan["values"] = daftar_jurusan

        self.tampilkan_semua()
        self.bersihkan_input()
        messagebox.showinfo("Sukses", "Data mahasiswa berhasil ditambahkan!")

    def update_mahasiswa(self):
        nim = self.entry_nim.get().strip()

        if nim not in self.daftar_mahasiswa:
            messagebox.showwarning("Peringatan", "Pilih data mahasiswa yang akan diubah!")
            return

        nama = self.entry_nama.get().strip()
        jurusan = self.entry_jurusan.get().strip()
        ipk_input = self.entry_ipk.get().strip()

        if not nama or not jurusan or not ipk_input:
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return

        try:
            ipk = float(ipk_input)
            if not 0 <= ipk <= 4:
                messagebox.showwarning("Peringatan", "IPK harus antara 0 sampai 4!")
                return
        except ValueError:
            messagebox.showerror("Kesalahan", "IPK harus berupa angka!")
            return

        mahasiswa = self.daftar_mahasiswa[nim]
        mahasiswa.nama = nama
        mahasiswa.jurusan = jurusan
        mahasiswa.update_ipk(ipk)

        self.tampilkan_semua()
        self.bersihkan_input()
        messagebox.showinfo("Sukses", "Data mahasiswa berhasil diperbarui!")

    def hapus_mahasiswa(self):
        nim = self.entry_nim.get().strip()
        if not nim:
            selected = self.tree.selection()
            if selected:
                nim = self.tree.item(selected[0], "values")[0]

        if nim in self.daftar_mahasiswa:
            del self.daftar_mahasiswa[nim]
            self.tampilkan_semua()
            self.bersihkan_input()
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil dihapus!")
        else:
            messagebox.showwarning("Peringatan", "Pilih data mahasiswa yang akan dihapus!")

    def cari_mahasiswa(self):
        kata_kunci = self.entry_cari.get().strip().lower()
        self.tree.delete(*self.tree.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():
            if (
                kata_kunci in mahasiswa.nim.lower()
                or kata_kunci in mahasiswa.nama.lower()
            ):
                self.tree.insert(
                    "",
                    "end",
                    iid=mahasiswa.nim,
                    values=(
                        mahasiswa.nim,
                        mahasiswa.nama,
                        mahasiswa.jurusan,
                        f"{mahasiswa.ipk:.2f}"
                    )
                )

    def filter_jurusan(self):
        jurusan = self.combo_jurusan.get()
        self.tree.delete(*self.tree.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():
            if jurusan == "Semua" or mahasiswa.jurusan == jurusan:
                self.tree.insert(
                    "",
                    "end",
                    iid=mahasiswa.nim,
                    values=(
                        mahasiswa.nim,
                        mahasiswa.nama,
                        mahasiswa.jurusan,
                        f"{mahasiswa.ipk:.2f}"
                    )
                )

    def tampilkan_semua(self):
        self.combo_jurusan.set("Semua")
        self.tree.delete(*self.tree.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():
            self.tree.insert(
                "",
                "end",
                iid=mahasiswa.nim,
                values=(
                    mahasiswa.nim,
                    mahasiswa.nama,
                    mahasiswa.jurusan,
                    f"{mahasiswa.ipk:.2f}"
                )
            )

        self.perbarui_statistik()

    def ekspor_data(self):
        if not self.daftar_mahasiswa:
            messagebox.showwarning("Peringatan", "Belum ada data mahasiswa untuk diekspor!")
            return

        lokasi = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text File", "*.txt")],
            title="Simpan Data Mahasiswa"
        )

        if not lokasi:
            return

        with open(lokasi, "w", encoding="utf-8") as file:
            file.write("DAFTAR DATA MAHASISWA\n")
            file.write("-" * 50 + "\n")
            for mahasiswa in self.daftar_mahasiswa.values():
                file.write(mahasiswa.info() + "\n")

        messagebox.showinfo("Sukses", "Data mahasiswa berhasil diekspor!")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiMahasiswa(root)
    root.mainloop()
    