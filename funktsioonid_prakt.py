# Lihtsad aritmeetilised tehted

# Kirjuta funktsioon arithmetic, mis võtab 3 argumenti: kaks arvu ja tehte märgi. Kui märk on +, 
# liida arvud; kui -, lahuta; kui *, korruta; kui /, jaga esimene arv teisega. Muul juhul tagasta sõne "Tundmatu tehe".

arv1 = int(input("Sisesta arv1: "))
arv2 = int(input("Sisesta arv2: "))
arvutus = input("Vali arvutus: ")
def arithmetic(arv1, arv2, arvutus):
    if arvutus == "+":
        return arv1 + arv2
    elif arvutus == "-":
        return arv1 - arv2
    elif arvutus == "*":
        return arv1 * arv2
    elif arvutus == "/":
        return arv1 / arv2
    else: 
        return("Tundmatu tehe!")
print(arithmetic(arv1, arv2, arvutus))

# Ruut

# Kirjuta funktsioon square, mis võtab ühe argumendi – ruudu külje pikkuse. Funktsioon tagastab kolm väärtust: ruudu ümbermõõdu, pindala ja diagonaali.

külg = float(input("Sisesta ruudu külje pikkuse: "))
def square(külg):
    P = 4 * külg
    S = külg ** 2
    d = külg * 2 ** 0.5
    return P, S, d
print(square(külg))

#  Aastaajad

# Kirjuta funktsioon season, mis võtab ühe argumendi – kuu numbri (1 kuni 12). Funktsioon tagastab aastaaja: talv, kevad, suvi või sügis.

kuu = int(input("Sisesta kuu: "))
def season(kuu):
    if kuu in (12, 1, 2):
        return "Talv"
    elif kuu in (3, 4, 5):
        return "Kevad"
    elif kuu in (6, 7, 8):
        return "Suvi"
    elif kuu in (9, 10, 11):
        return "Sügis"
    else:
        return "Viga!"
print(season(kuu))

#    Keskmine arv

# Kirjuta funktsioon average, mis võtab argumendiks arvude loendi ja tagastab nende aritmeetilise keskmise. 
# Kui loend on tühi, tagasta None. Vihje: sum(numbers) / len(numbers).

number1 = int(input("Sisesta number: "))
number2 = int(input("Sisesta number: "))
def average(numbers):
    if len(numbers) == 0:
        return "None"
    else:
        return sum(numbers) / len(numbers)
print(average([number1, number2]))

# Suurim ja väikseim

# Kirjuta funktsioon min_max, mis võtab argumendiks arvude loendi ja tagastab kaks arvu: kõigepealt väikseima, siis suurima. Vihje: min(numbers), max(numbers).

number1 = int(input("Sisesta number: "))
number2 = int(input("Sisesta teine number: "))
number3 = int(input("Sesesta järgmine number: "))
def min_max(numbers):
    return min(numbers), max(numbers)
print(min_max([number1, number2, number3]))