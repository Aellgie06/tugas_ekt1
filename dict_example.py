# DICTIONARY EXAMPLE

mahasiswa = {
    "nama": "Andi",
    "nim": "23101123",
    "jurusan": "Teknik Informatika"
}

print("Data Mahasiswa:", mahasiswa)
print("Nama:", mahasiswa["nama"])
print("NIM:", mahasiswa["nim"])

mahasiswa["nama"] = "Andi Wijaya"
print("Setelah mengubah nama:", mahasiswa)

mahasiswa["angkatan"] = 2023
print("Setelah menambah angkatan:", mahasiswa)

del mahasiswa["jurusan"]
print("Setelah menghapus jurusan:", mahasiswa)

print("\nLooping key-value:")
for key, value in mahasiswa.items():
    print(f"{key}: {value}")
