class Hero:
    # Variabel class (private)
    __jumlah = 0

    def __init__(self, nama, health, att_power, armor):
        # Atribut private dasar
        self.__name = nama
        self.__health_standar = health
        self.__att_power_standar = att_power
        self.__armor_standar = armor

        # Atribut level & exp
        self.__level = 1
        self.__exp = 0

        # Atribut dinamis (berdasarkan level)
        self.__health_max = self.__health_standar * self.__level
        self.__att_power = self.__att_power_standar * self.__level
        self.__armor = self.__armor_standar * self.__level

        # Health saat ini
        self.__health = self.__health_max

        # Setiap objek baru menambah jumlah hero
        Hero.__jumlah += 1

    # Getter untuk gainEXP (tidak digunakan, tapi wajib ada)
    @property
    def gainEXP(self):
        pass

    # Setter untuk gainEXP
    @gainEXP.setter
    def gainEXP(self, add_exp):
        self.__exp += add_exp

        # Cek apakah naik level
        while self.__exp >= 100:
            self.__exp -= 100
            self.__level += 1
            print(f"{self.__name} level up!")

            # Hitung ulang atribut dinamis
            self.__health_max = self.__health_standar * self.__level
            self.__att_power = self.__att_power_standar * self.__level
            self.__armor = self.__armor_standar * self.__level

            # Setiap level up, darah kembali full
            self.__health = self.__health_max

    # Method serangan (sederhana)
    def attack(self, musuh):
        print(f"{self.__name} menyerang {musuh.__name}")
        self.gainEXP = 50  # Tambah exp tiap serangan

    # Getter info (read-only)
    @property
    def info(self):
        return (
            f"{self.__name} (Level {self.__level})\n"
            f"\tHealth : {self.__health}/{self.__health_max}\n"
            f"\tAttack : {self.__att_power}\n"
            f"\tArmor  : {self.__armor}"
        )

slardar = Hero("Slardar", 100, 5, 10)
axe = Hero("Axe", 100, 5, 10)

print(slardar.info)
print("-" * 30)

slardar.attack(axe)
slardar.attack(axe)
slardar.attack(axe)

print("-" * 30)
print(slardar.info)
