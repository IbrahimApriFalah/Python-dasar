#width & multiline

#data
data_nama = "baim"
data_usia = 18
data_tinggi = 170.5
data_berat = 71.2

#string standard
data_string = f"nama: {data_nama}, usia: {data_usia}, tinggi badan: {data_tinggi}, berat badan: {data_berat}."
print(5 * "=" + "DATA STRING" + "=" * 5)
print(data_string)

#string multiline (dengan menggunakan newline/enter (\n))
data_string = f"nama: {data_nama} \nusia: {data_usia} \ntinggi badan: {data_tinggi} \nberat badan: {data_berat}"
print("\n" + 5 * "=" + "DATA STRING" + "=" * 5)
print(data_string)

#string multiline (kutip triplest)
data_string = f"""nama: {data_nama}
usia: {data_usia}
tinggi badan: {data_tinggi}
berat badan: {data_berat}
"""
print("\n" + 5 * "=" + "DATA STRING" + "=" * 5)
print(data_string)

#mengatur lebar
data_string = f"""nama        : {data_nama}
nama        : {data_nama:>10}
usia        : {data_usia}
tinggi badan: {data_tinggi}
berat badan : {data_berat}
"""
print("\n" + 5 * "=" + "DATA STRING" + "=" * 5)
print(data_string)
