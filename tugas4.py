# ==========================================
# 1. List - Akses & Manipulasi
# ==========================================
print("--- 1. LIST ---")
# Membuat list dengan >= 6 elemen campuran
my_list = [10, "Python", 3.14, True, "Mahasiswa", 2026, "Coding"]

print("List Awal          :", my_list)
print("Elemen Pertama     :", my_list[0])
print("Elemen Terakhir    :", my_list[-1])
print("Slicing [1:6:2]    :", my_list[1:6:2]) # Mengambil dari indeks 1 sampai 5, lompat 2

print("\n[Manipulasi List]")
my_list.append("Baru")
print("Setelah append()   :", my_list)

my_list.insert(2, "Disisipkan")
print("Setelah insert()   :", my_list)

my_list.extend(["A", "B"])
print("Setelah extend()   :", my_list)

item_pop = my_list.pop()
print(f"Setelah pop()      : {my_list} (Item yang dikeluarkan: '{item_pop}')")

my_list.remove(3.14)
print("Setelah remove()   :", my_list)
print("\n")


# ==========================================
# 2. Tuple - Immutability & Unpacking
# ==========================================
print("--- 2. TUPLE ---")
# Membuat tuple dengan >= 5 elemen
my_tuple = ("Merah", "Kuning", "Hijau", "Biru", "Ungu", "Hitam")

print("Data Tuple         :", my_tuple)
print("Panjang Tuple      :", len(my_tuple))
print("Akses Indeks ke-2  :", my_tuple[2])

# Unpacking dengan *rest
warna1, warna2, *warna_lainnya = my_tuple
print("Unpacking var 1    :", warna1)
print("Unpacking var 2    :", warna2)
print("Unpacking sisa (*) :", warna_lainnya)
print("\n")


# ==========================================
# 3. Set - Keunikan & Operasi Himpunan
# ==========================================
print("--- 3. SET ---")
# Menunjukkan duplikat otomatis hilang saat inisialisasi
set_a = {1, 2, 3, 4, 5, 5, 5, 5} 
set_b = {4, 5, 6, 7, 8}

print("Set A (Duplikat hilang):", set_a)
print("Set B                  :", set_b)

print("Union (|)              :", set_a | set_b)
print("Intersection (&)       :", set_a & set_b)
print("Difference A - B (-)   :", set_a - set_b)
print("Symmetric Diff (^)     :", set_a ^ set_b)
print("\n")


# ==========================================
# 4. Dictionary - Key/Value Dasar
# ==========================================
print("--- 4. DICTIONARY ---")
mahasiswa = {
    "nama": "Alex",
    "nim": "10112026",
    "angkatan": 2024,
    "kota": "Batam"
}
print("Dict Awal          :", mahasiswa)

# Operasi
mahasiswa["jurusan"] = "Informatika" # Tambah key baru
mahasiswa["angkatan"] = 2025         # Ubah nilai key
del mahasiswa["nim"]                 # Hapus key (bisa juga pakai .pop("nim"))

print("Dict Setelah Diubah:", mahasiswa)
print("Keys()             :", list(mahasiswa.keys()))
print("Values()           :", list(mahasiswa.values()))
print("Items()            :", list(mahasiswa.items()))

print("\n[Iterasi Dictionary]")
for key, value in mahasiswa.items():
    print(f"- {key.capitalize()}: {value}")
print("\n")


# ==========================================
# 5. Nested Structures
# ==========================================
print("--- 5. NESTED STRUCTURES ---")
daftar_buku = [
    {"judul": "Belajar Algoritma", "penulis": "Budi", "tahun": 2018},
    {"judul": "Mastering Django", "penulis": "Siti", "tahun": 2022},
    {"judul": "Panduan Laravel", "penulis": "Joko", "tahun": 2019},
    {"judul": "Pemrograman Python", "penulis": "Dewi", "tahun": 2024}
]

print("Daftar Judul Buku:")
for buku in daftar_buku:
    print(f" > {buku['judul']}")

# Filter buku terbit >= 2020 menggunakan list comprehension
buku_baru = [buku["judul"] for buku in daftar_buku if buku["tahun"] >= 2020]
print("\nBuku terbitan tahun >= 2020:", buku_baru)
print("\n")


# ==========================================
# 6. Comprehension & Utilitas
# ==========================================
print("--- 6. COMPREHENSIONS ---")
# List comprehension (1-20)
list_genap = [x for x in range(1, 21) if x % 2 == 0]
list_kuadrat = [x**2 for x in range(1, 21)]
print("List Genap (1-20)  :", list_genap)
print("List Kuadrat (1-20):", list_kuadrat)

# Dict comprehension (1-10 mapping genap/ganjil)
dict_ganjil_genap = {x: ("Genap" if x % 2 == 0 else "Ganjil") for x in range(1, 11)}
print("Dict Ganjil/Genap  :", dict_ganjil_genap)

# Set comprehension (huruf unik lowercase)
kalimat = "Halo Dunia Python"
set_huruf_unik = {huruf.lower() for huruf in kalimat if huruf.isalpha()}
print("Set Huruf Unik     :", set_huruf_unik)
print("\n")


# ==========================================
# 7. Keanggotaan & Pencarian Sederhana
# ==========================================
print("--- 7. KEANGGOTAAN & PENCARIAN ---")
pencarian_item = "Python"
angka_cari = 5

# Cek in List
if pencarian_item in my_list:
    posisi = my_list.index(pencarian_item)
    print(f"'{pencarian_item}' ditemukan di dalam List pada indeks ke-{posisi}.")
else:
    print(f"'{pencarian_item}' TIDAK ditemukan di dalam List.")

# Cek in Set
if angka_cari in set_a:
    print(f"Angka {angka_cari} eksis di dalam Set A.")
else:
    print(f"Angka {angka_cari} tidak eksis di dalam Set A.")