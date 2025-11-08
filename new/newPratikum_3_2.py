class Kalkulator:
    """Kelas Kalkulator sederhana dengan operasi tambah dan kali."""

    def __init__(self, nilai_awal: int | float):
        """Inisialisasi dengan nilai awal."""
        self.nilai = nilai_awal

    def tambah(self, angka: int | float) -> int | float:
        """Menambahkan angka ke nilai saat ini."""
        self.nilai += angka
        return self.nilai

    @staticmethod
    def kali(a: int | float, b: int | float) -> int | float:
        """Mengalikan dua angka tanpa bergantung pada instance."""
        return a * b

calc = Kalkulator(10)

print(f"Hasil tambah: {calc.tambah(5)}")
print(f"Hasil kali: {Kalkulator.kali(5, 3)}")
