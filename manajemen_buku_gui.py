import tkinter as tk
from tkinter import messagebox, ttk, simpledialog


class Tugas:
    def __init__(self, judul, kategori, status="Belum Selesai"):
        self.judul = judul
        self.kategori = kategori
        self.status = status

    def to_dict(self):
        return {
            "judul": self.judul,
            "kategori": self.kategori,
            "status": self.status
        }


class AplikasiManajemenTugas:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List)")
        self.root.geometry("620x420")

        # Collections: List untuk menyimpan objek tugas
        self.daftar_tugas = []

        # Frame untuk input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()

        # Widget input
        tk.Label(frame_input, text="Judul Tugas:").grid(row=0, column=0, sticky=tk.W)
        self.entry_judul = tk.Entry(frame_input, width=32)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Kategori:").grid(row=1, column=0, sticky=tk.W)
        self.entry_kategori = tk.Entry(frame_input, width=32)
        self.entry_kategori.grid(row=1, column=1, padx=5, pady=5)

        # Frame untuk tombol
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        tk.Button(
            frame_tombol, text="Tambah Tugas", command=self.tambah_tugas
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame_tombol, text="Edit Tugas", command=self.edit_tugas
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame_tombol, text="Tandai Selesai", command=self.tandai_selesai
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            frame_tombol, text="Hapus Tugas", command=self.hapus_tugas
        ).pack(side=tk.LEFT, padx=5)

        # Treeview untuk menampilkan data
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(
            frame_tabel,
            columns=("Judul", "Kategori", "Status"),
            show="headings"
        )
        self.tree.heading("Judul", text="Judul Tugas")
        self.tree.heading("Kategori", text="Kategori")
        self.tree.heading("Status", text="Status")

        self.tree.column("Judul", width=260)
        self.tree.column("Kategori", width=160)
        self.tree.column("Status", width=140, anchor=tk.CENTER)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def refresh_treeview(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for tugas in self.daftar_tugas:
            self.tree.insert("", tk.END, values=(tugas.judul, tugas.kategori, tugas.status))

    def tambah_tugas(self):
        judul = self.entry_judul.get().strip()
        kategori = self.entry_kategori.get().strip()

        if judul and kategori:
            tugas_baru = Tugas(judul, kategori, "Belum Selesai")
            self.daftar_tugas.append(tugas_baru)
            self.refresh_treeview()

            self.entry_judul.delete(0, tk.END)
            self.entry_kategori.delete(0, tk.END)
            messagebox.showinfo("Sukses", "Tugas berhasil ditambahkan!")
        else:
            messagebox.showwarning("Peringatan", "Harap isi judul dan kategori tugas!")

    def edit_tugas(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan diedit!")
            return

        index = self.tree.index(selected_item[0])
        tugas_lama = self.daftar_tugas[index]

        judul_baru = simpledialog.askstring(
            "Edit Tugas", "Masukkan judul tugas baru:", initialvalue=tugas_lama.judul
        )
        if judul_baru is None:
            return

        kategori_baru = simpledialog.askstring(
            "Edit Kategori", "Masukkan kategori baru:", initialvalue=tugas_lama.kategori
        )
        if kategori_baru is None:
            return

        if judul_baru.strip() and kategori_baru.strip():
            tugas_lama.judul = judul_baru.strip()
            tugas_lama.kategori = kategori_baru.strip()
            self.refresh_treeview()
            messagebox.showinfo("Sukses", "Tugas berhasil diperbarui!")
        else:
            messagebox.showwarning("Peringatan", "Judul dan kategori tidak boleh kosong!")

    def tandai_selesai(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin ditandai selesai!")
            return

        index = self.tree.index(selected_item[0])
        self.daftar_tugas[index].status = "Selesai"
        self.refresh_treeview()
        messagebox.showinfo("Sukses", "Status tugas diubah menjadi Selesai!")

    def hapus_tugas(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan dihapus!")
            return

        index = self.tree.index(selected_item[0])
        del self.daftar_tugas[index]
        self.refresh_treeview()
        messagebox.showinfo("Sukses", "Tugas berhasil dihapus!")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiManajemenTugas(root)
    root.mainloop()