#format fungtion
#def variabel(parameter):
#    kode yang dijalankan
#    return hasil     






#penjumlahan
def tambah(a, b):
    return a + b
penjumalahan = tambah(5, 3)
print(penjumalahan)

#perkalian
def kali(a, b):
    return a * b
perkalian = kali(2, 5)
print(perkalian)

#luas persegi
def LP(a): 
    return a * a
lp = LP(5)
print(lp)

#ganjil genap
def GG(a):
    if a % 2 == 0 :
        return "Genap"
    else: 
        return "Ganjil"
angka = GG(10)
print(angka)

#angka terbesar
def AB(a, b, c): 
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
Angka = AB(1, 2, 10)
print(Angka)

#jumlah huruf teks
def JHT(a):
    return len(a)
Huruf = JHT("ada")
print(Huruf)

#huruf fokal
def HF(a):
    hf = "aiueo"
    total = 0

    for huruf in a:
        if huruf.lower() in hf:
            total += 1
    return total
print(HF("halo"))

#faktorial
def faktorial(a):
    hasil = 1
    for i in range(1, a + 1):
        hasil *= i
    return hasil
print(faktorial(3))

#balik kata
def BK(teks):
    hasil = ""

    for i in range(len(teks)-1, -1, -1):
        hasil += teks[i]
    return hasil
balik_kata = BK("python")
print(balik_kata)

#cek password
def val_password(password):
    if len(password) < 8:
        return "Terlalu pendek"

    ada_angka = False

    for huruf in password:
        if huruf.isdigit():
            ada_angka = True

    if not ada_angka:
        return "Harus ada angka"

    return "Valid"
print(val_password("halo1234"))

#salam
def salam(nama):
    print("halo", nama)
salam("arsy")

#kuadrat
def kuadrat(a):
    return a ** 2
print(kuadrat(10))

