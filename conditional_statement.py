#Conditional statement - if/elif/else

def drink(money):
    if money >= 8000:
        print("Selamat Minum")
    else: 
        print("uang anda kurang")
uang = int(input("masukan uangmu: "))
drink(uang)

def alcohol(age,money):
    if (age >= 21) and (money >= 20000):
        print("Selamat minum!")
    elif (age >= 21) and (money < 20000): 
        print("Uang anda kurang!")
    elif (age < 21) and (money >= 20000):
        print("Anda belum cukup umur!")
    else: 
        print("Lu niat ga sih?")
umur = int(input("masukan umur anda: "))
duit = int(input("Masukan uang anda: "))
alcohol(umur,duit)