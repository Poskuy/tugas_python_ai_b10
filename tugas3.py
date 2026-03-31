# ==========================================
# 1. Deklarasi Variabel dan Tipe Data
# ==========================================
nama_hobi = "Merakit PC dan Coding" # String
jumlah_kunci_keyboard = 87          # Integer (misalnya keyboard TKL)
kapasitas_mesin_cc = 399.5          # Float (misalnya motor CB400)
sedang_kuliah = True                # Boolean
game_favorit = ["Project Zomboid", "RDR 2", "Valorant", "CS2", "Roblox"] # List

print("--- 1. Deklarasi Variabel ---")
print(f"Hobi: {nama_hobi} (Tipe: {type(nama_hobi).__name__})")
print(f"Kapasitas Mesin: {kapasitas_mesin_cc} cc (Tipe: {type(kapasitas_mesin_cc).__name__})")
print(f"Status Mahasiswa: {sedang_kuliah} (Tipe: {type(sedang_kuliah).__name__})")
print("\n")


# ==========================================
# 2. Manipulasi String
# ==========================================
print("--- 2. Manipulasi String ---")
teks_tambahan = " Menggunakan Python"
gabungan_string = nama_hobi + teks_tambahan

print("String Awal    :", nama_hobi)
print("Gabungan String:", gabungan_string)
print("Panjang String :", len(gabungan_string), "karakter")
print("Huruf Besar    :", gabungan_string.upper())
print("Huruf Kecil    :", gabungan_string.lower())
print("\n")


# ==========================================
# 3. Operasi Matematika Sederhana
# ==========================================
print("--- 3. Operasi Matematika ---")
a = 25
b = 7

print(f"Nilai a = {a}, b = {b}")
print("Penjumlahan (a + b)      :", a + b)
print("Pengurangan (a - b)      :", a - b)
print("Perkalian (a * b)        :", a * b)
print("Pembagian (a / b)        :", a / b)
print("Pembagian Bulat (a // b) :", a // b)
print("Sisa Bagi/Modulus (a % b):", a % b)
print("\n")


# ==========================================
# 4. List dan Akses Elemen
# ==========================================
print("--- 4. List dan Akses Elemen ---")
print("Daftar game awal:", game_favorit)

# Menampilkan elemen tertentu (ingat indeks Python dimulai dari 0)
print("Game urutan ke-2 (indeks 1):", game_favorit[1]) 

# Menambahkan item baru ke akhir list
game_favorit.append("Minecraft")
print("Setelah ditambahkan (append) :", game_favorit)

# Menghapus item berdasarkan nama nilainya
game_favorit.remove("Roblox")
print("Setelah dihapus (remove)     :", game_favorit)

# Menghapus dan mengambil item terakhir dari list
game_terakhir = game_favorit.pop()
print(f"Setelah item terakhir '{game_terakhir}' dikeluarkan (pop):", game_favorit)
print("\n")


# ==========================================
# 5. Penggunaan Input dari User
# ==========================================
print("--- 5. Input User ---")
# Meminta input dari pengguna
nama_user = input("Masukkan nama Anda: ")
umur_user = input("Masukkan umur Anda: ")

# Mencetak kalimat perkenalan menggunakan f-string
print(f"Halo, nama saya {nama_user} dan umur saya {umur_user} tahun.")