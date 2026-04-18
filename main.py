import time
meme_dict = {
            "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
            "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
            "ROFL": "tanggapan terhadap lelucon",
            "SHEESH" : "sedikit ketidaksetujuan",
            "CREEPY" : "menakutkan, tidak menyenangkan",
            "AGGRO" : "untuk menjadi agresif/marah"
            }
Kata = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")
if Kata in meme_dict.keys():
    # Apa yang harus kita lakukan jika kata itu ditemukan?
    print(meme_dict[Kata])
    time.sleep(1)
    Kata = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")
else:
    # Apa yang harus kita lakukan jika kata itu tidak ditemukan?
    print("Kata tidak ditemukan, Kontak --- jika menemukan kosakata baru.")
    time.sleep(1)
    Kata = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")
