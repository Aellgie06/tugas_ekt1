# TUPLE EXAMPLE

data_mahasiswa = ("Budi", 20, "Teknik Informatika")

print("Data Mahasiswa:", data_mahasiswa)
print("Nama:", data_mahasiswa[0])
print("Umur:", data_mahasiswa[1])

print("\nTuple tidak dapat diubah elemennya.")

print("\nLooping isi tuple:")
for item in data_mahasiswa:
    print("-", item)
