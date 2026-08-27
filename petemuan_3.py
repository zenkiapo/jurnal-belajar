print("Penjumlahan (+)")
print (2 + 3)
print (2. + 3)
print (2 + 3.)
print (2. + 3.)
print (2 + -3)
print (2 + -3.)
print (2. + -3.)



# teks yang dimiringkan

# Dari percobaan operator penjumlahan, apakah semua baris menghasilkan output yang sama? Jelaskan alasanmu! (semua baris menghasilkan output yang sama yaitu 5.0, karena operator penjumlahan (+) dapat digunakan untuk menjumlahkan bilangan bulat (integer) dan bilangan desimal (float). jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu 5.0)
# Apakah fungsi tanda (#) pada kode di atas? (tanda # berfungsi untuk membuat dokumentasi pada kode program, yang memungkinan penulis code untuk memudahkan dalam membaca flow code agar mudah di pahami oleh developer lain. comment digunakan untuk melewatkan baris code agar tidak dijalankan oleh terminal atau compiler)
# (2 + 3) dan (2. + 3) memberikan hasil yang sama secara matematis, namun apakah maksud tanda titik (.) tersebut? apakah berhubungan dengan tipe data? jelaskan (tanda titik pada akhir bilangan berfungsi untuk mendefinisikan bilangan menjadi tipe data float. jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu 5.0)




print("Pengurangan (-)")
print (3 - 2)
print (3. - 2)
print (3 - 2.)
print (3. - 2.)
print (3. - -2.)
# Dari percobaan operator pengurangan, apakah semua baris menghasilkan output yang sama? Jelaskan alasanmu!( semua baris menghasilkan output yang sama namun tipe data yang berbeda, karena operator pengurangan (-) dapat digunakan untuk mengurangkan bilangan bulat (integer) dan bilangan desimal (float). jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu 1.0)

print("Perkalian (*)")
print(2 * 3)
print(2 * 3.)
print(2. * 3)
print(2. * 3.)
# Dari percobaan operator perkalian, apakah semua baris menghasilkan output yang sama? Jelaskan alasanmu! (semua baris menghasilkan output yang sama yaitu 6.0, karena operator perkalian (*) dapat digunakan untuk mengalikan bilangan bulat (integer) dan bilangan desimal (float). jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu 6.0)

print("Pembagian (/)")
print(6 / 3)
print(6 / 3.)
print(6. / 3)
print(6. / 3.)

# Dari percobaan operator pembagian, apakah semua baris menghasilkan output yang sama? Jelaskan alasanmu! (semua baris menghasilkan output yang sama yaitu 2.0, karena operator pembagian (/) dapat digunakan untuk membagi bilangan bulat (integer) dan bilangan desimal (float). jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu 2.0)
# Apakah operator penjumlahan, pengurangan, perkalian, dan pembagian memiliki pola yang sama? Jelaskan! ( ya, operator penjumlahan, pengurangan, perkalian, dan pembagian memiliki pola yang sama yaitu jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu tipe data float)


print("Floor division (//)")
print(6 // 5)
print(6. // 5)
print(6 // 5.)
print(6. // 4.)

print(-6 // 5.)
print(6 // -4)

# Berdasarkan hasil percobaan, apakah fungsi dari operator floor division (//)? (operator floor division berfungsi untuk membagi dua bilangan dan membulatkan hasilnya ke bawah (floor) ke bilangan bulat terdekat. jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu tipe data float)

print("Modulo (%)")
print (10 % 3)
print (10 % 4)
print (10 % 2)
# Berdasarkan hasil percobaan, apakah fungsi dari operator modulo (%)? (operator modulo berfungsi untuk menghasilkan sisa dari pembagian dua bilangan. jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu tipe data float)   

print("Pangkat(**)")
print(2 ** 3)
print(2 ** 3.)
print(2. ** 3)
print(2. ** 3.) 
# Dari percobaan operator pangkat, apakah semua baris menghasilkan output yang sama? Jelaskan alasanmu!( semua baris menghasilkan output yang sama yaitu 8.0, karena operator pangkat (**) dapat digunakan untuk menghitung pangkat dari bilangan bulat (integer) dan bilangan desimal (float). jika salah satu operandnya adalah float, maka hasilnya akan menjadi float. sehingga semua baris menghasilkan output yang sama yaitu 8.0)
print("Bindings")
print(9 % 6 % 2)
print(2 ** 2 ** 3)

# Pada baris pertama terdapat 2 operator modulo, operasi mana yang dijalankan terlebih dahulu?( yang dijalan+kan terlebih dahulu adalah operator modulo yang paling kiri, yaitu 9 % 6. hasil dari operasi ini adalah 3, kemudian hasilnya akan digunakan untuk operasi modulo berikutnya yaitu 3 % 2, sehingga hasil akhirnya adalah 1)
# Pada baris ke dua juga terdapat 2 operator pangkat, operasi mana yang dijalankan terlebih dahulu?( yang dijalankan terlebih dahulu adalah operator pangkat yang paling kanan, yaitu 2 ** 3. hasil dari operasi ini adalah 8, kemudian hasilnya akan digunakan untuk operasi pangkat berikutnya yaitu 2 ** 8, sehingga hasil akhirnya adalah 256)
# Apakah terdapat kesamaan pola antara kedua baris kode tersebut? Jelaskan alasanmu! (pola yang sama adalah operator yang paling kanan akan dijalankan terlebih dahulu, sehingga hasil dari operasi tersebut akan digunakan untuk operasi berikutnya. ini disebut dengan operator precedence atau prioritas operator. sehingga hasil akhirnya akan berbeda jika urutan operator diubah)
# Bagaimana dengan operator lain? Apakah memiliki pola yang sama? (pola yang sama adalah operator yang paling kanan akan dijalankan terlebih dahulu, sehingga hasil dari operasi tersebut akan digunakan untuk operasi berikutnya. ini disebut dengan operator precedence atau prioritas operator. sehingga hasil akhirnya akan berbeda jika urutan operator diubah)

print("Parentheses")
print((5 * ((25 % 13) + 100) / (2 * 13)) // 2)

# Operator mana yang dijalankan terlebih dahulu? Mengapa demikian? (operator yang dijalankan terlebih dahulu adalah operator yang berada di dalam tanda kurung, yaitu (25 % 13). hasil dari operasi ini adalah 12, kemudian hasilnya akan digunakan untuk operasi berikutnya yaitu ((12) + 100) / (2 * 13). sehingga hasil akhirnya adalah 2.0. ini disebut dengan operator precedence atau prioritas operator. sehingga hasil akhirnya akan berbeda jika urutan operator diubah)

print("variabel assignment and interpreter")
x = 1
x = 2
x = 3
print (x)
# Terdapat 3 variable x pada kode tersebut, apa output yang dihasilkan oleh print (x)? Mengapa demikian? Jelaskan alasanmu!(outputnya adalah 3 karena variable x di assign 3 kali, sehingga nilai terakhir dari variable x adalah 3. ini disebut dengan variable assignment atau penugasan variable. sehingga hasil akhirnya akan berbeda jika urutan assignment diubah)