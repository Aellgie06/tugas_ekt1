# LIST EXAMPLE

buah = ["apel", "jeruk", "mangga", "pisang"]

print("Daftar buah:", buah)
print("Buah pertama:", buah[0])
print("Buah terakhir:", buah[-1])

buah.append("anggur")
print("Setelah menambah 'anggur':", buah)

buah.remove("jeruk")
print("Setelah menghapus 'jeruk':", buah)

buah[1] = "melon"
print("Setelah mengubah elemen kedua menjadi 'melon':", buah)

print("\nLooping isi list:")
for item in buah:
    print("-", item)
