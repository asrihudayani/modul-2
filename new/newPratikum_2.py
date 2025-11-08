class RekeningBank:
    """Kelas untuk merepresentasikan rekening bank dengan proteksi saldo."""

    def __init__(self, nama, saldo_awal):
        self.nama = nama
        self.__saldo = saldo_awal  # atribut private untuk melindungi saldo

    def lihat_saldo(self):
        """Menampilkan saldo rekening dengan format rupiah."""
        print(f"Saldo {self.nama}: Rp{self.__saldo:,}")

    @property
    def saldo(self):
        """Mencegah akses langsung ke saldo."""
        raise AttributeError("ERROR: Akses langsung ke saldo tidak diizinkan!")

    def setor(self, jumlah):
        """Menambah saldo rekening."""
        if jumlah > 0:
            self.__saldo += jumlah
            print(f"{self.nama} menyetor Rp{jumlah:,}")
        else:
            print("Jumlah setor harus lebih dari 0!")

    def tarik(self, jumlah):
        """Mengurangi saldo rekening jika saldo mencukupi."""
        if 0 < jumlah <= self.__saldo:
            self.__saldo -= jumlah
            print(f"{self.nama} menarik Rp{jumlah:,}")
        else:
            print("Penarikan gagal! Saldo tidak mencukupi atau jumlah tidak valid.")

akun_budi = RekeningBank("Budi", 1_000_000)

print(f"Nama pemilik akun: {akun_budi.nama}\n")

# Akses saldo dengan benar
akun_budi.lihat_saldo()

# Transaksi
akun_budi.setor(500_000)
akun_budi.tarik(200_000)
akun_budi.lihat_saldo()

# Akses langsung saldo (akan error)
print("\nMencoba akses langsung ke saldo...")
print(akun_budi.saldo)
