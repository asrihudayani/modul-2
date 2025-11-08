class Siswa:
    """Kelas Siswa dengan getter dan setter menggunakan @property."""

    def __init__(self, nama: str, nilai_awal: int):
        """Inisialisasi objek siswa dengan nama dan nilai awal tervalidasi."""
        self.nama = nama
        # Pemanggilan otomatis ke setter
        self.nilai = nilai_awal

    # === GETTER ===
    @property
    def nilai(self) -> int:
        """Mengambil nilai siswa (read-only property)."""
        print("(Memanggil getter @property)")
        return self.__nilai

    # === SETTER ===
    @nilai.setter
    def nilai(self, nilai_baru: int):
        """Mengatur nilai siswa dengan validasi (0–100)."""
        print(f"(Memanggil setter @nilai.setter dengan nilai {nilai_baru})")
        if 0 <= nilai_baru <= 100:
            self.__nilai = nilai_baru
            print("Nilai berhasil diupdate.")
        else:
            print(f"Gagal! Nilai {nilai_baru} tidak valid (harus 0–100).")

susi = Siswa("Susi", 80)

print("\n" + "-" * 30)

# A. Mengubah nilai (terlihat seperti atribut, tapi memanggil SETTER)
susi.nilai = 101

print("-" * 30)

susi.nilai = 90

print("-" * 30)

# B. Membaca nilai (terlihat seperti atribut, tapi memanggil GETTER)
print(f"Nilai {susi.nama} sekarang: {susi.nilai}")
