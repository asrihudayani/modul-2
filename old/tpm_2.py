class Hero:
    # variabel class (private)
    __jumlah = 0

    def __init__(self, nama, health, attPower, armor):
        # atribut private dasar
        self.__name = nama
        self.__healthStandar = health
        self.__attPowerStandar = attPower
        self.__armorStandar = armor

        # atribut level & exp
        self.__level = 1
        self.__exp = 0

        # atribut dinamis (berdasarkan level)
        self.__healthMax = self.__healthStandar * self.__level
        self.__attPower = self.__attPowerStandar * self.__level
        self.__armor = self.__armorStandar * self.__level

        # health saat ini
        self.__health = self.__healthMax

        # setiap objek baru menambah jumlah hero
        Hero.__jumlah += 1

    # getter untuk gainEXP (diperlukan agar setter bisa dibuat)
    @property
    def gainEXP(self):
        pass

    # setter untuk gainEXP
    @gainEXP.setter
    def gainEXP(self, addEXP):
        self.__exp += addEXP
        # cek apakah naik level
        while self.__exp >= 100:
            self.__exp -= 100
            self.__level += 1
            print(f"{self.__name} level up")

            # hitung ulang atribut dinamis
            self.__healthMax = self.__healthStandar * self.__level
            self.__attPower = self.__attPowerStandar * self.__level
            self.__armor = self.__armorStandar * self.__level

            # setiap level up, darah full lagi
            self.__health = self.__healthMax

    # method attack
    def attack(self, musuh):
        # serangan sederhana (tidak menghitung damage)
        self.gainEXP = 50  # tambahkan exp
        # kamu bisa tambahkan efek damage jika mau nanti

    # getter info (read-only)
    @property
    def info(self):
        return f"{self.__name} level {self.__level}: \n" \
               f"\thealth = {self.__health}/{self.__healthMax} \n" \
               f"\tattack = {self.__attPower} \n" \
               f"\tarmor = {self.__armor}"

slardar = Hero('slardar', 100, 5, 10)
axe = Hero('axe', 100, 5, 10)

print(slardar.info)

slardar.attack(axe)
slardar.attack(axe)
slardar.attack(axe)

print(slardar.info)
