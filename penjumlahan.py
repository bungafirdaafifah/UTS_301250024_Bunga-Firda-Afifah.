# Fungsi rekursif untuk menghitung jumlah digit angka
def penjumlahan(n):

    # Kondisi berhenti (base case)
    # Jika n = 0 maka proses berhenti
    # dan mengembalikan nilai 0
    #
    # Kenapa 0?
    # Karena sudah tidak ada digit lagi
    # yang akan dijumlahkan
    if n == 0:
        return 0

    else:

        # Proses rekursif
        # n % 10
        # digunakan untuk mengambil digit terakhir
        # Contoh:
        # 123 % 10 = 3
        # n // 10
        # digunakan untuk menghapus digit terakhir
        # Contoh:
        # 123 // 10 = 12
        # Maka:
        # penjumlahan(123)
        # = 3 + penjumlahan(12)
        # penjumlahan(12)
        # = 2 + penjumlahan(1)
        # penjumlahan(1)
        # = 1 + penjumlahan(0)
        # penjumlahan(0)
        # = 0
        # Jadi:
        # 3 + 2 + 1 + 0 = 6

        return n % 10 + penjumlahan(n // 10)


# Menampilkan judul program
print("Menghitung penjumlahan rekursif dari sebuah angka.")


# Meminta pengguna memasukkan angka
# lalu diubah menjadi integer
n = int(input("Masukkan angka: "))


# Memanggil fungsi rekursif
# dan menyimpan hasilnya ke variabel hasil
hasil = penjumlahan(n)


# Membuat tampilan penjumlahan digit
#
# str(n)
# mengubah angka menjadi string
#
# join()
# menggabungkan setiap digit
# dengan tanda +
#
# Contoh:
# 123 → 1 + 2 + 3
tampilan = " + ".join(str(digit) for digit in str(n))


# Menampilkan hasil akhir
#
# Contoh output:
# 1 + 2 + 3 = 6
print(f"{tampilan} = {hasil}")

# SIMULASI REKURSI
# Misal input:
# n = 123
#
# Langkah 1:
# penjumlahan(123)
# = 3 + penjumlahan(12)
#
# Langkah 2:
# penjumlahan(12)
# = 2 + penjumlahan(1)
#
# Langkah 3:
# penjumlahan(1)
# = 1 + penjumlahan(0)
#
# Langkah 4:
# penjumlahan(0)
# = 0
#
# Maka:
#
# = 3 + 2 + 1 + 0
# = 6
# ALUR PROGRAM
#
# Input angka
# Ambil digit terakhir (%10)
# Hilangkan digit terakhir (//10)
# Panggil fungsi lagi
# Berhenti saat angka = 0
# Jumlahkan semua digit
# Tampilkan hasil akhir
