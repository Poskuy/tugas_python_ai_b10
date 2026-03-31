def greet(nama: str) -> str:
    """Mengembalikan teks sapaan."""
    return f"Halo, {nama}!"

def tambah(a: float, b: float = 0.0) -> float:
    """Mengembalikan hasil penjumlahan a + b."""
    return a + b

def rata_rata(angka: list[float]) -> float:
    """Mengembalikan rata-rata dari list angka (2 angka di belakang koma)."""
    if not angka:
        return 0.0
    
    hasil = sum(angka) / len(angka)
    return round(hasil, 2)

class Student:
    def __init__(self, nama: str, nim: str):
        self.nama = nama
        self.nim = nim
        self.nilai: list[float] = []

    def tambah_nilai(self, skor: float):
        """Menambah satu nilai ke dalam list nilai."""
        self.nilai.append(skor)

    def rata_nilai(self) -> float:
        """Mengembalikan rata-rata nilai menggunakan fungsi rata_rata() global."""
        return rata_rata(self.nilai)

    def status(self, threshold: float = 70.0) -> str:
        """Menentukan status kelulusan berdasarkan threshold."""
        if self.rata_nilai() >= threshold:
            return "LULUS"
        else:
            return "TIDAK LULUS"

    def __str__(self):
        """Mengembalikan representasi string ringkas dari objek Student."""
        return f"Student(nama='{self.nama}', nim='{self.nim}', rata={self.rata_nilai()}, status={self.status()})"


if __name__ == "__main__":
    # === FUNCTIONS ===
    print("=== FUNCTIONS ===")
    print(greet("Arifian"))
    print(f"tambah(5, 7) \t\t= {tambah(5, 7)}")
    print(f"tambah(10) \t\t= {tambah(10)}")
    print(f"rata_rata([80, 90, 100]) = {rata_rata([80, 90, 100])}")
    print(f"rata_rata([]) \t\t= {rata_rata([])}")
    print()

    # === CLASS STUDENT ===
    print("=== CLASS STUDENT ===")
    
    # Membuat Mahasiswa 1
    mhs1 = Student(nama="Budi", nim="A123")
    mhs1.tambah_nilai(80.0)
    mhs1.tambah_nilai(85.5)
    mhs1.tambah_nilai(82.0)
    
    # Membuat Mahasiswa 2
    mhs2 = Student(nama="Siti", nim="A124")
    mhs2.tambah_nilai(60.0)
    mhs2.tambah_nilai(65.0)

    # Cetak objek Mahasiswa 1 (memanggil __str__)
    print(mhs1)
    # Cetak rata-rata dan status lulus/tidak secara spesifik
    print(f"-> Rata-rata nilai {mhs1.nama}: {mhs1.rata_nilai()}")
    print(f"-> Status {mhs1.nama}: {mhs1.status()}\n")

    # Cetak objek Mahasiswa 2 (memanggil __str__)
    print(mhs2)
    # Cetak rata-rata dan status lulus/tidak secara spesifik
    print(f"-> Rata-rata nilai {mhs2.nama}: {mhs2.rata_nilai()}")
    print(f"-> Status {mhs2.nama}: {mhs2.status()}")