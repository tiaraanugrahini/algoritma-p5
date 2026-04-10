def buat_matriks(b, k, nama):
    print(f"\nIsi Matriks {nama}:")
    return [[int(input(f"{nama}[{i+1}][{j+1}]: ")) for j in range(k)] for i in range(b)]

while True:
    print("\n1.Tambah | 2.Kurang | 3.Kali | 0.Keluar")
    pilih = input("Pilih Menu: ")

    if pilih == '0': break
    
    b = int(input("Input baris: "))
    k = int(input("Input kolom: "))

    A = buat_matriks(b, k, "A")
    B = buat_matriks(b, k, "B")

    if pilih == '1':
        hasil = [[A[i][j] + B[i][j] for j in range(k)] for i in range(b)]
    elif pilih == '2':
        hasil = [[A[i][j] - B[i][j] for j in range(k)] for i in range(b)]
    elif pilih == '3':
        hasil = [[A[i][j] * B[i][j] for j in range(k)] for i in range(b)]
    else:
        continue

    print("\nHasilnya:")
    for baris in hasil:
        print(baris)