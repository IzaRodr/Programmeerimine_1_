# Töö 3.1 Lihtsad programmid tsüklite teemal

#1
#  Sisestatakse 15 arvu.
# Määrata, mitu neist on täisarvud.
# for kasutades
from ast import Break, Try, TryStar
from sys import breakpointhook


for i in range(15):
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
           print(f"{arv} on täisarv.")
        else:
               print(f"{arv} ei ole täisarv.")
    except ValueError:
        print("Palun sisestage arv.")

# while kasutades
i = 0
while i < 15:
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
           print(f"{arv} on täisarv.")
        else:
               print(f"{arv} ei ole täisarv.")
    except ValueError:
        print("Palun sisestage arv.")
    i += 1

# while True ja break kasutades
i = 0
while True:
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
            print(f"{arv} on täisarv.")
        else:
            print(f"{arv} ei ole täisarv.")
        i += 1  # arvude lugemine, ainult siis kui sisestus on õige
        if i==15:
                break
    except ValueError:
        print("Palun sisestage arv.")

#2
# Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.
# for kasutades 
try:
    A = int(input("Sisesta arv A: "))
    summa = 0
    for i in range(1, A + 1):
        summa += i
    print(f"Summa vahemikus 1 kuni {A} on {summa}.")
except ValueError:
    print("Palun sisestage täisarv.")

# while kasutades
try:
    A = int(input("Sisesta arv A: "))
    summa = 0
    i = 1
    while i <= A:
        summa += i
    i += 1
    print(f"Summa vahemikus 1 kuni {A} on {summa}.")
except ValueError:
        print("Palun sisestage arv.")

 # 3
 # Sisestatakse 8 arvu.
# Leida nende korrutis (ainult positiivsete arvude puhul).
korrutis=1
for i in range(8):
    try:
        arv = float(input(f"{i +1}. arv: "))
        if arv > 0:
            korrutis *= arv
    except ValueError:
        print("Palun sisestage arv.")
print(f"Positiivsete arvude korrutis on {korrutis}.")

# 4
# Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
# 10^2, 11^2, 12^2, ..., 20^2
# for kasutades
for i in range(10, 21):
    print(f"{i}^2 = {i**2}")

# while kasutades
i = 10
while i <= 20:
    print(f"{i}^2 = {i**2}")
    i += 1

#5
#  Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.
# N väärtus sisestatakse klaviatuurilt.
# for kasutades
try:
    N = int(input("Sisesta arv N: "))
    summa = 0
    for i in range(N):
        arv = float(input(f"Sisesta {i +1}. arv: "))
        if arv < 0:
            summa += arv
    print(f"Negatiivsete arvude summa on {summa}.")
except ValueError:
    print("Palun sisestage täisarv.")

#6
# Klaviatuurilt sisestatakse N arvu.
# Koosta programm, mis määrab sisestatud arvude seast:

# negatiivsete arvude arvu,

# positiivsete arvude arvu,

# nullide arvu.
# (N väärtus sisestatakse klaviatuurilt.)
try:
    N = int(input("Sisesta arvude kogus N: "))
    negatiivsed = 0
    positiivsed = 0
    nullid = 0
    for i in range(N):
        try:
            arv = float(input(f"{i + 1}. arv: "))
            if arv < 0:
                negatiivsed += 1
            elif arv > 0:
                positiivsed += 1
            else:
                nullid += 1
        except ValueError:
            print("Palun sisestage arv.")
    print(f"Positiivsete arvude arv: {positiivsed}")
    print(f"Negatiivsete arvude arv: {negatiivsed}")
    print(f"Nullide arv: {nullid}")
except ValueError:
    print("Palun sisestage täisarv.")

  #7
  # Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].

  # Ülesannete valik

while True:
    print("\n MINU ÜLESANDED")
    print("1. Ülesanne 1")
    print("2. Ülesanne 2")
    print("3. Ülesanne 3")
    print("4. Ülesanne 4")
    print("5. Ülesanne 5")
    print("6. Ülesanne 6")
    print("7. Ülesanne 7")
    print("0. Välja")
    valik=int(input("Vali ülesanne"))
    if valik=="0":
        print("Viga! Proovi uuesti")
        break
    elif valik == 1:
        print("Ülesanne 1:")
    elif valik == 2:
        print("Ülesanne 2:")
    elif valik == 3:
        print("Ülesanne 3:")
    elif valik == 4:
        print("Ülesanne 4:")
    elif valik == 5:
        print("Ülesanne 5:")
    elif valik == 6:
        print("Ülesanne 6:")
    elif valik == 7:
        print("Ülesanne 7:")
else:
    print("Vali ülesane 1-7!")