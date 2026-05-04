# =====================================
# PYTHON NOTES
# Topic : Variables, Data Types, Methods
# Author : Arsy
# =====================================


# =========================
# STRING
# =========================
# String adalah tipe data untuk teks

name = "Arsy"

print("Original:", name)

# contoh method string
print("Upper:", name.upper())      # mengubah huruf menjadi besar
print("Lower:", name.lower())      # mengubah huruf menjadi kecil
print("Replace:", name.replace("A", "K"))  # mengganti huruf
print("Length:", len(name))        # menghitung jumlah karakter


# =========================
# INTEGER
# =========================
# Integer adalah tipe data angka tanpa desimal

age = 16

print("\nOriginal:", age)

# operasi pada integer
print("Tambah 5:", age + 5)
print("Kali 2:", age * 2)
print("Type:", type(age))   # mengecek tipe data


# =========================
# FLOAT
# =========================
# Float adalah angka dengan desimal

height = 170.5

print("\nOriginal:", height)

print("Tambah 1.5:", height + 1.5)
print("Dibulatkan:", round(height))  # method pembulatan
print("Type:", type(height))


# =========================
# LIST
# =========================
# List adalah kumpulan data

tools = ["nmap", "wireshark", "burpsuite"]

print("\nOriginal:", tools)

# method list
tools.append("nikto")   # menambah item
print("Append:", tools)

tools.remove("nmap")    # menghapus item
print("Remove:", tools)

print("Jumlah item:", len(tools))


# =========================
# BOOLEAN
# =========================
# Boolean hanya memiliki dua nilai:
# True atau False

is_hacker = True

print("\nBoolean value:", is_hacker)
print("Type:", type(is_hacker))


# =========================
# SIMPLE AUTOMATION EXAMPLE
# =========================
# contoh penggunaan variable untuk automation

base_ip = "192.168.1."

print("\nScanning example:")

for i in range(1,5):
    target = base_ip + str(i)
    print("Testing IP:", target)