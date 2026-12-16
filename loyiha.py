import json
import os


class Modul:
    def __init__(self, nomi, darslar):
        self.nomi = nomi
        self.darslar = darslar  # Masalan: ["1-dars", "2-dars"]


class Kurs:
    def __init__(self, nomi):
        self.nomi = nomi
        self.modullar = []

    def modul_qoshish(self, modul):
        self.modullar.append(modul)

    def jami_darslar(self):
        return sum(len(m.darslar) for m in self.modullar)


class Talaba:
    def __init__(self, ism, kurs):
        self.ism = ism
        self.kurs = kurs
        self.korilgan = []

    def dars_korish(self, dars):
        barcha_darslar = [d for m in self.kurs.modullar for d in m.darslar]
        if dars in barcha_darslar and dars not in self.korilgan:
            self.korilgan.append(dars)

    def foiz(self):
        jami = self.kurs.jami_darslar()
        if jami == 0:
            return 0
        return round(len(self.korilgan) / jami * 100, 1)

    def saqlash(self, fayl="progress.json"):
        data = {
            "ism": self.ism,
            "kurs": self.kurs.nomi,
            "korilgan": self.korilgan,
            "foiz": self.foiz()
        }
        with open(fayl, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def yuklash(self, fayl="progress.json"):
        if os.path.exists(fayl):
            with open(fayl, "r", encoding="utf-8") as f:
                data = json.load(f)
                if data.get("ism") == self.ism:
                    self.korilgan = data.get("korilgan", [])



if __name__ == "__main__":
    m1 = Modul("Asoslar", ["Kirish", "O'zgaruvchilar", "Shartlar"])
    m2 = Modul("OOP", ["Klasslar", "Meros"])

    kurs = Kurs("Python")
    kurs.modul_qoshish(m1)
    kurs.modul_qoshish(m2)

    talaba = Talaba("Sarvinoz", kurs)
    talaba.yuklash()

    talaba.dars_korish("Kirish")
    talaba.dars_korish("O'zgaruvchilar")

    print(f"{talaba.ism} ning progressi: {talaba.foiz()}%")
    talaba.saqlash()