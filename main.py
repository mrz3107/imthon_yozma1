ism = input("Ismingizni kiriting: ")
uzunligi = len(ism)
teskarisi = ism[::-1]
print("Uzunligi - " + str(uzunligi) + ", Teskarisi - \"" + teskarisi + "\"")

matn = input("Kamida 10 ta so'zdan iborat matn kiriting: ")
a_soni = matn.lower().count('a')
print("Matndagi 'a' harflari soni: " + str(a_soni))

yangi_matn = matn.replace('a', 'o').replace('A', 'O')
print("Almashtirilgan matn: " + yangi_matn)

son = int(input("Son kiriting: "))

bolinuvchilar = []

if son % 2 == 0:
    bolinuvchilar.append("2")
if son % 3 == 0:
    bolinuvchilar.append("3")
if son % 5 == 0:
    bolinuvchilar.append("5")

if len(bolinuvchilar) == 0:
    print(son)
else:
    natija = "Bu son " + " va ".join(bolinuvchilar) + " ga qoldiqsiz bo'linadi"
    print(natija)