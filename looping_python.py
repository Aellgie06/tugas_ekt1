# LOOPING PYTHON

print("Looping for dari 1 sampai 5:")
for i in range(1, 6):
    print(i)

print("\nLooping while dari 5 sampai 1:")
angka = 5
while angka > 0:
    print(angka)
    angka -= 1

buah = ["apel", "mangga", "jeruk"]
print("\nLooping list:")
for b in buah:
    print(b)

print("\nNested loop:")
for i in range(3):
    for j in range(3):
        print(f"{i},{j}", end="  ")
    print()
