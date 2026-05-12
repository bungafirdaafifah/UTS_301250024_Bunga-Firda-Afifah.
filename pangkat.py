# Fungsi rekursif untuk menghitung perpangkatan
def pangkat(x, n):

    # Kondisi berhenti (base case)
    # Jika pangkat sudah 0
    # maka hasilnya 1
    # karena bilangan apa pun berpangkat 0 = 1
    if n == 0:
        return 1

    else:

        # Proses rekursif
        # Rumus:
        # xⁿ = x × xⁿ⁻¹
        #
        # Contoh:
        # 2³ = 2 × 2²
        # 2² = 2 × 2¹
        # 2¹ = 2 × 2⁰
        # 2⁰ = 1
        #
        # Maka:
        # 2³ = 2 × 2 × 2 × 1
        #      = 8

        return x * pangkat(x, n - 1)


# Menampilkan judul program
print("Menghitung pangkat rekursif dari sebuah angka.")

# Input angka dasar (basis)
x = int(input("Masukkan angka (basis): "))

# Input nilai pangkat
n = int(input("Masukkan pangkat: "))

# Memanggil fungsi rekursif
hasil = pangkat(x, n)

# Menampilkan hasil akhir
print(f"{x} pangkat {n} = {hasil}")



# SIMULASI PERHITUNGAN REKURSI
#
# Misal input:
# x = 2
# n = 3
#
# Langkah 1:
# pangkat(2,3)
# = 2 × pangkat(2,2)
#
# Langkah 2:
# pangkat(2,2)
# = 2 × pangkat(2,1)
#
# Langkah 3:
# pangkat(2,1)
# = 2 × pangkat(2,0)
#
# Langkah 4:
# pangkat(2,0)
# = 1
#
# Maka hasil akhirnya:
#
# = 2 × 2 × 2 × 1
# = 8
#

# ALUR PROGRAM
#
# Input basis dan pangkat
# Cek apakah pangkat = 0
# Jika ya = return 1
# Jika tidak = lakukan rekursi dengan rumus:
# x × pangkat(x, n-1)
# Rekursi berjalan terus
# Hasil dikalikan dengan x setiap kali pangkat berkurang 1
# Output hasil akhir
