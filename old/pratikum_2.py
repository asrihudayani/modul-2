class RekeningBank:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.saldo = saldo 


akun_budi = RekeningBank("Budi", 1000000)
print(f"Saldo awal Budi: {akun_budi.saldo}")

akun_budi.saldo = -5000000
print(f"Saldo akhir Budi: {akun_budi.saldo}")

# Perbaikan Kode

class RekeningBank:
    def __init__(self, nama, saldo):
        self.nama = nama          
        self.__saldo = saldo     

    def lihat_saldo(self):
        print(f"Saldo {self.nama}: Rp{self.__saldo}")

    @property
    def saldo(self):
        raise AttributeError("ERROR: Akses langsung ke saldo tidak diizinkan!")

akun_budi = RekeningBank("Budi", 1000000)
print(f"Nama pemilik akun: {akun_budi.nama}")

print(f"Saldo awal Budi: {akun_budi.saldo}")
