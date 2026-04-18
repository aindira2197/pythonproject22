class SozSarlavchi:
    def __init__(self, matn):
        self.matn = matn

    def sozlar(self):
        sozlar = self.matn.split()
        return sozlar

    def saralash(self):
        sozlar = self.sozlar()
        sozlar.sort()
        return sozlar

    def barcha_so_z(self):
        sozlar = self.sozlar()
        barcha_so_z = []
        for soz in sozlar:
            if soz.lower() not in barcha_so_z:
                barcha_so_z.append(soz.lower())
        barcha_so_z.sort()
        return barcha_so_z

    def takrorlanish(self):
        sozlar = self.sozlar()
        takrorlanish = {}
        for soz in sozlar:
            if soz.lower() in takrorlanish:
                takrorlanish[soz.lower()] += 1
            else:
                takrorlanish[soz.lower()] = 1
        return takrorlanish

    def chiqarish(self):
        saralangan_sozlar = self.saralash()
        barcha_so_z = self.barcha_so_z()
        takrorlanish = self.takrorlanish()
        print("Saralangan so'zlar:")
        for soz in saralangan_sozlar:
            print(soz)
        print("\nBarcha so'zlar:")
        for soz in barcha_so_z:
            print(soz)
        print("\nSo'zlar takrorlanishi:")
        for soz, son in takrorlanish.items():
            print(f"{soz}: {son}")


def main():
    matn = "Bu bir misol matn Bu matn uchun so'zlar saralash dasturi"
    dastur = SozSarlavchi(matn)
    dastur.chiqarish()

def misollar():
    misol1 = "Men yaxshi o'qiyman"
    misol2 = "Dasturlashda tajriba bor"
    misol3 = "Kompyuter bilimini chuqur o'rganaman"

    dastur1 = SozSarlavchi(misol1)
    dastur2 = SozSarlavchi(misol2)
    dastur3 = SozSarlavchi(misol3)

    print("Misolda so'zlar saralash")
    dastur1.chiqarish()
    print("\nIkkinchi misolda:")
    dastur2.chiqarish()
    print("\nUchinchi misolda:")
    dastur3.chiqarish()


if __name__ == "__main__":
    main()
    misollar()