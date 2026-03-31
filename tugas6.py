import os
import numpy as np
import pandas as pd

# (Opsional) set seed agar output angka acak konsisten
np.random.seed(42)

# ==========================================
# OOP Sederhana: Class GradeBook
# ==========================================
class GradeBook:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def average(self) -> float:
        """Mengembalikan rata-rata dari kolom nilai."""
        return float(self.df['nilai'].mean())

    def pass_rate(self, threshold: float = 70.0) -> float:
        """Mengembalikan persentase siswa yang lulus berdasarkan threshold."""
        if self.df.empty:
            return 0.0
        passed = len(self.df[self.df['nilai'] >= threshold])
        return (passed / len(self.df)) * 100

    def save_summary(self, path: str):
        """Menambahkan (append) ringkasan dari GradeBook ke file .txt."""
        with open(path, 'a') as f:
            f.write("\n=== RINGKASAN DARI OOP GRADEBOOK ===\n")
            f.write(f"Total Data Mahasiswa: {len(self.df)}\n")
            f.write(f"Rata-rata Nilai: {self.average():.2f}\n")
            f.write(f"Persentase Lulus: {self.pass_rate():.2f}%\n")
        print(f"-> Ringkasan GradeBook berhasil ditambahkan ke '{path}'")

    def __str__(self):
        """String ringkas memuat jumlah data & rata-rata."""
        return f"GradeBook(jumlah_data={len(self.df)}, rata_rata={self.average():.2f})"


# ==========================================
# Demo Eksekusi
# ==========================================
if __name__ == "__main__":
    
    # ---------------------------------------------------------
    # 1. NumPy – Data & Statistik
    # ---------------------------------------------------------
    print("=== NUMPY ===")
    
    # Membuat array NumPy berisi 15 data nilai acak antara 50 hingga 100
    nilai_array = np.random.randint(50, 101, size=15)
    
    # Menghitung statistik menggunakan fungsi NumPy
    rata_rata = np.mean(nilai_array)
    median = np.median(nilai_array)
    std_dev = np.std(nilai_array)
    nilai_min = np.min(nilai_array)
    nilai_max = np.max(nilai_array)
    
    print(f"Data Nilai (Array): {nilai_array}")
    print(f"Rata-rata         : {rata_rata:.2f}")
    print(f"Median            : {median}")
    print(f"Standar Deviasi   : {std_dev:.2f}")
    print(f"Nilai Min         : {nilai_min}")
    print(f"Nilai Max         : {nilai_max}\n")

    # ---------------------------------------------------------
    # 2. pandas – DataFrame
    # ---------------------------------------------------------
    print("=== PANDAS ===")
    
    # Membuat DataFrame dengan minimal 5 baris (kita buat 7 baris)
    # Mengambil sebagian nilai dari array NumPy di atas
    data = {
        'nama': ['Arifian', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita'],
        'nim': ['101', '102', '103', '104', '105', '106', '107'],
        'nilai': nilai_array[:7] 
    }
    df = pd.DataFrame(data)
    
    # Menambahkan kolom 'status'
    # Menggunakan np.where untuk kondisional sederhana secara vektorisasi
    df['status'] = np.where(df['nilai'] >= 70, 'LULUS', 'TIDAK LULUS')
    
    print("5 Baris Pertama DataFrame:")
    print(df.head())
    print()

    # ---------------------------------------------------------
    # 3. File I/O – Tulis Ringkasan ke .txt
    # ---------------------------------------------------------
    file_path = "ringkasan_tugas6.txt"
    
    # Menghitung jumlah lulus/tidak untuk ringkasan
    jml_lulus = len(df[df['status'] == 'LULUS'])
    jml_tidak_lulus = len(df[df['status'] == 'TIDAK LULUS'])
    
    # Menulis ke file teks (mode 'w' untuk overwrite/membuat file baru)
    with open(file_path, 'w') as f:
        f.write("=== RINGKASAN STATISTIK NUMPY ===\n")
        f.write(f"Rata-rata       : {rata_rata:.2f}\n")
        f.write(f"Median          : {median}\n")
        f.write(f"Standar Deviasi : {std_dev:.2f}\n")
        f.write(f"Nilai Terendah  : {nilai_min}\n")
        f.write(f"Nilai Tertinggi : {nilai_max}\n")
        
        f.write("\n=== RINGKASAN DATAFRAME ===\n")
        f.write(f"Jumlah Baris Data  : {len(df)}\n")
        f.write(f"Jumlah Lulus       : {jml_lulus}\n")
        f.write(f"Jumlah Tidak Lulus : {jml_tidak_lulus}\n")
        
    print(f"-> Ringkasan awal berhasil ditulis ke '{file_path}'\n")

    # ---------------------------------------------------------
    # 4. OOP: GradeBook
    # ---------------------------------------------------------
    print("=== OOP: GRADEBOOK ===")
    
    # Membuat objek GradeBook
    buku_nilai = GradeBook(df)
    
    # Menampilkan print(obj), average(), dan pass_rate()
    print(buku_nilai)
    print(f"Rata-rata dari class   : {buku_nilai.average():.2f}")
    print(f"Persentase Kelulusan   : {buku_nilai.pass_rate():.2f}%")
    
    # Memanggil method save_summary (akan menambahkan/append teks ke file yang sama)
    buku_nilai.save_summary(file_path)