
nama = input("Masukkan Nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan Kelas: ")
hobi = input("Masukkan Hobi: ")


print("\n=== BIODATA MAHASISWA ===")
print(f"Nama  : {nama}")
print(f"NIM   : {nim}")
print(f"Kelas : {kelas}")
print(f"Hobi  : {hobi}")

# Meminta input nilai
tugas = float(input("Masukkan nilai Tugas : "))
uts   = float(input("Masukkan nilai UTS   : "))
uas   = float(input("Masukkan nilai UAS   : "))

# Menghitung nilai akhir
nilai_akhir = (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)

# Menentukan keterangan kelulusan
if nilai_akhir >= 60:
    keterangan = "Lulus"
else:
    keterangan = "Tidak Lulus"

# Menampilkan hasil
print("\n===== HASIL PERHITUNGAN NILAI =====")
print(f"Nilai Akhir   : {nilai_akhir:.2f}")
print(f"Keterangan    : {keterangan}")
print("====================================")
