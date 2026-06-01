import random

# Menentukan angka rahasia
angka_rahasia = random.randint(1, 100)
tebakan = 0
jumlah_tebakan = 0

print(" Selamat datang di Game Tebak Angka!")
print("Saya telah memilih angka antara 1 sampai 100.")

while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan tebakan Anda: "))
    jumlah_tebakan += 1
    
    if tebakan < angka_rahasia:
        print("Terlalu rendah! Coba lagi.")
    elif tebakan > angka_rahasia:
        print(" Terlalu tinggi! Coba lagi.")
    else:
        print(f" Selamat! Anda berhasil menebak angka {angka_rahasia}")
        print(f"Anda membutuhkan {jumlah_tebakan} kali tebakan.")

print("Terima kasih telah bermain! 👋")