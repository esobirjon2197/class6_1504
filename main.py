
# 16-m
class Universitet:
    def __init__(self, nomi, shahar, talabalar_soni):
        self.nomi = nomi
        self.shahar = shahar
        self.talabalar_soni = talabalar_soni

u1 = Universitet("TATU", "Toshkent", 20000)
print(u1.nomi)
print(u1.shahar)
print(u1.talabalar_soni)


u2 = Universitet("SamDU", "Samarqand", 15000)
print(u2.nomi)
print(u2.shahar)
print(u2.talabalar_soni)


# 17-m
class Film:
    def __init__(self, nomi, janr, davomiyligi, reyting):
        self.nomi = nomi
        self.janr = janr
        self.davomiyligi = davomiyligi
        self.reyting = reyting

f1 = Film("Inception", "fantastika", 148, 9)
print(f1.nomi)
print(f1.janr)
print(f1.davomiyligi)
print(f1.reyting)

f2 = Film("Titanic", "drama", 195, 8)
print(f2.nomi)
print(f2.janr)
print(f2.davomiyligi)
print(f2.reyting)


# 18-m
class Dokon:
    def __init__(self, nomi, manzil, turi):
        self.nomi = nomi
        self.manzil = manzil
        self.turi = turi

d1 = Dokon("Korzinka", "Toshkent", "supermarket")
print(d1.nomi)
print(d1.manzil)
print(d1.turi)

d2 = Dokon("Havas", "Samarqand", "market")
print(d2.nomi)
print(d2.manzil)
print(d2.turi)



# 19-m
class Hayvon:
    def __init__(self, nomi, turi, yoshi, rang):
        self.nomi = nomi
        self.turi = turi
        self.yoshi = yoshi
        self.rang = rang

h1 = Hayvon("Rex", "it", 3, "qora")
print(h1.nomi)
print(h1.turi)
print(h1.yoshi)
print(h1.rang)

h2 = Hayvon("Mushukcha", "mushuk", 2, "oq")
print(h2.nomi)
print(h2.turi)
print(h2.yoshi)
print(h2.rang)

h3 = Hayvon("Simba", "sher", 5, "sariq")
print(h3.nomi)
print(h3.turi)
print(h3.yoshi)
print(h3.rang)


# 20-m
class Kompyuter:
    def __init__(self, protsessor, operativ_xotira, disk, narx):
        self.protsessor = protsessor
        self.operativ_xotira = operativ_xotira
        self.disk = disk
        self.narx = narx

k1 = Kompyuter("Intel i5", "8GB", "512GB SSD", 700)
print(k1.protsessor)
print(k1.operativ_xotira)
print(k1.disk)
print(k1.narx)

k2 = Kompyuter("Intel i7", "16GB", "1TB SSD", 1200)
print(k2.protsessor)
print(k2.operativ_xotira)
print(k2.disk)
print(k2.narx)


