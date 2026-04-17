def fibonacci(N):
    if N <= 1:
        return N
    else:
        return fibonacci(N-1) + fibonacci(N-2)

def tampilkan_barisan(suku):
    print(f"\nBarisan Fibonacci sebanyak {suku} suku:")
    for i in range(1, suku + 1):
        print(f"F({i}) = {fibonacci(i)}")

def perkalian(m, n):
    print(f"\nHasil {m} x {n} = {m * n}")

while True:
    print("\nNim Genap")
    print("MENU PROGRAM FIBONACCI")
    print("1. Barisan Fibonacci")
    print("2. M kali N")
    print("0. Keluar")

    pilihan = input("\nMasukkan pilihan : ")

    if pilihan == "1":
        suku = int(input("Masukkan jumlah suku : "))
        tampilkan_barisan(suku)
    elif pilihan == "2":
        m = int(input("Masukkan m : "))
        n = int(input("Masukkan n : "))
        perkalian(m, n)
    elif pilihan == "0":
        print("\nTerima kasih! Program selesai.")
        break
    else:
        print("\nPilihan tidak valid! Coba lagi.")
