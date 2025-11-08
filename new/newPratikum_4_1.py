class Siswa:
    """Kelas Siswa dengan sistem getter dan setter untuk validasi nilai."""

    def __init__(self, nama: str, nilai: int):
        """Inisialisasi objek Siswa dengan nama dan nilai awal yang tervalidasi."""
        self.nama = nama
        self.__nilai = 0
        self.set_nilai(nilai)

    # === GETTER ===
    def get_nilai(self) -> int:
        """Mengambil nilai siswa (read-only)."""
        print(f"Mengakses nilai milik {self.nama}")
        return self.__nilai

    # === SETTER ===
    def set_nilai(self, nilai_baru: int):
        """Mengatur nilai siswa dengan validasi rentang 0–100."""
        print(f"Setter dipanggil untuk {self.nama} dengan nilai {nilai_baru}")
        if 0 <= nilai_baru <= 100:
            self.__nilai = nilai_baru
            print(f"Nilai berhasil diupdate menjadi {self.__nilai}")
        else:
            print(f"Gagal! Nilai {nilai_baru} tidak valid. Harus antara 0–100.")

budi = Siswa("Budi", 70)

print("\n🔄 Update Nilai:")
budi.set_nilai(95)   
budi.set_nilai(105)  

print(f"\n🎯 Nilai akhir {budi.nama}: {budi.get_nilai()}")
