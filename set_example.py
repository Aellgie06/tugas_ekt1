# SET EXAMPLE

angka = {1, 2, 3, 4, 5}

print("Set angka:", angka)

angka.add(6)
print("Setelah menambah angka 6:", angka)

angka.remove(3)
print("Setelah menghapus angka 3:", angka)

print("\nSet tidak memiliki index dan urutannya tidak tetap.")

ganjil = {1, 3, 5, 7}
genap = {2, 4, 6, 8}

print("\nUnion:", ganjil.union(genap))
print("Intersection:", ganjil.intersection({3, 5, 9}))
print("Difference:", ganjil.difference({1, 7}))
