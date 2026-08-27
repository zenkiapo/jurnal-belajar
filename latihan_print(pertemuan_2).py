# ------------------------------------
# tugas 1: blablabla
# deskripsi tugas
# ------------------------------------

# Bagian 1: Mencetak pola menggunakan pengulangan string dan penggabungan
# Setiap baris pola dibuat dengan mengulang substring tertentu dua kali
# dan diakhiri dengan karakter newline "\n". Seluruh blok digabungkan
# menjadi satu string dan dicetak dengan satu panggilan `print()`.
print(
    "    *      " * 2,
    "   * *     " * 2,
    "  *   *    " * 2,
    " *     *   " * 2,
    "***   ***  " * 2,
    "  *   *    " * 2,
    "  *   *    " * 2,
    "  *****    " * 2,
    sep=chr(10)
)


# Bagian 2: D-
# emonstrasi penggunaan f-string, list comprehension, dan `join()`
# - `enumerate()` memberi indeks `i` untuk memilih format kutipan
# - Jika `i==0`, kata dibungkus dengan tanda kutip tunggal ganda: "..."
# - Jika `i==1`, dibungkus dengan dua pasang tanda kutip: ""...""
# - Jika `i==2` (selain 0 dan 1), dibungkus dengan triple quotes: """..."""
# Hasilnya setiap elemen diakhiri newline, lalu digabung dan dicetak.
print(
	"".join(
		[
			f'"{w}"\n' if i == 0
			else f'""{w}""\n' if i == 1
			else f'"""{w}"""\n'
			for i, w in enumerate(["I' am", "Learning", "Python"])  # daftar kata
		]
	),
	end=""
)


# Bagian 3: Cara yang lebih sederhana untuk menghasilkan output yang sama
# Menggunakan string multiline (triple-quoted) yang memuat persis teks keluaran
print('''"I' am"
""Learning""
"""Python"""''')



print(3 + 2 * 5)