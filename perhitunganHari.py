total_hari = int(input("Masukkan Jumlah Hari Proyek : "))

tahun = total_hari // 365
sisa_hari = total_hari % 365

bulan = total_hari // 30

hari = total_hari % 30

print(f"Hasil Konversi : {tahun} tahun, {bulan} bulan, {hari} hari.")