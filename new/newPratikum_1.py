class Hero:
    """Kelas Hero dengan contoh atribut publik, protected, dan private."""

    # Class variables
    jumlah = 0
    __private_jumlah = 0

    def __init__(self, name, health):
        """Inisialisasi atribut hero."""
        self.name = name
        self.health = health

        # Atribut dengan tingkat akses berbeda
        self.__private = "private"
        self._protected = "protected"
        Hero.jumlah += 1
        Hero.__private_jumlah += 1


# Membuat objek hero
hero_1 = Hero("Atsu", 100)

# Menampilkan isi atribut objek
print("=== Atribut Instance ===")
print(hero_1.__dict__)

print("\n=== Atribut Kelas ===")
print(Hero.__dict__)

# Mengakses atribut private class dengan name mangling
print("\n=== Mengakses Private Class Variable ===")
print(Hero._Hero__private_jumlah)
