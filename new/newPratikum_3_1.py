class Mobil:
    """Kelas untuk merepresentasikan produksi mobil di pabrik."""

    # Variabel kelas
    total_mobil_dibuat = 0

    def __init__(self, nama):
        """Inisialisasi objek mobil baru dan hitung jumlah produksi."""
        self.nama = nama
        Mobil.total_mobil_dibuat += 1
        print(f"🚗 Mobil '{self.nama}' berhasil dibuat!")

    def nyalakan_mesin(self):
        """Menyalakan mesin mobil."""
        print(f"Mesin {self.nama} menyala!")

    @classmethod
    def get_total_produksi(cls):
        """Menampilkan total mobil yang telah diproduksi."""
        print(f"Total produksi: {cls.total_mobil_dibuat} unit mobil.")


Mobil.get_total_produksi()

print("\n--- Membuat Mobil ---")
avanza = Mobil("Avanza")
xenia = Mobil("Xenia")
print("---------------------\n")

Mobil.get_total_produksi()

print()
avanza.nyalakan_mesin()
xenia.nyalakan_mesin()
