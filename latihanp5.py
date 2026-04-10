mahasiswa = [ ["10121001", "Asep"], ["10121002", "Budi"], ["10121003", "Cecep"]]
nilai = [
    [50, 70, 40, 80],
    [78, 78, 80, 65],
    [57, 88, 67, 69]
]

rata_mhs = {nama: sum(nilai[i])/len(nilai[i]) for i, (nim, nama) in enumerate(mahasiswa)}
terpintar = max(rata_mhs, key=rata_mhs.get)

rata_mk = [sum(mk)/len(mk) for mk in zip(*nilai)]
nama_mk_terkecil = rata_mk.index(min(rata_mk))

print("Mahasiswa Terpintar: {} (Nilai: {})".format(terpintar, round(rata_mhs[terpintar], 2)))
print("Mata Kuliah Nilai Terkecil: MK {} (Nilai: {})".format(nama_mk_terkecil+1, round(rata_mk[nama_mk_terkecil], 2)))