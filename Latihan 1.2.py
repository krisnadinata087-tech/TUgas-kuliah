# Program latihan 1.2: Input tipe data dan variabel 
# Nama file: File Latihan 1.2. Input tipe data dan variabel.py

# --- 1. Mengambil data menggunakan input dari user ---

# Input string (default)
nama = input("Masukkan Nama Lengkap: ")

# Input integer (harus di-convert menggunakan int())
usia = int(input("Masukkan Usia (Angka): "))

# Input float (harus di-convert menggunakan float())
tinggi_badan = float(input("Masukkan Tinggi Badan (Contoh 170.5): "))

# Input string lainnya
alamat = input("Masukkan Alamat: ")
pekerjaan = input("Masukkan Pekerjaan: ")
hobi = input("Masukkan Hobi: ")

# Input boolean sederhana (mengecek jika user mengetik 'y')
is_active = input("Apakah status Anda aktif? (y/n): ").lower() == 'y'

# --- 2. Menampilkan data beserta tipe datanya ---

print("\n" + "="*50)
print("--- Latihan 1.2: Hasil Output Data & Tipe Data ---")
print("="*50)

print(f"Nama      : {nama:<15} | Tipe: {type(nama)}")
print(f"Usia      : {usia:<15} | Tipe: {type(usia)}")
print(f"Tinggi    : {tinggi_badan:<15} | Tipe: {type(tinggi_badan)}")
print(f"Alamat    : {alamat:<15} | Tipe: {type(alamat)}")
print(f"Pekerjaan : {pekerjaan:<15} | Tipe: {type(pekerjaan)}")
print(f"Hobi      : {hobi:<15} | Tipe: {type(hobi)}")
print(f"Status    : {str(is_active):<15} | Tipe: {type(is_active)}")

# --- 3. Tambahkan komentar pada kode program tersebut (Sudah dilakukan di atas) ---
