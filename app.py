import time
print("-----------------------------------------------")
while True:
    nama = input("Masukkan nama: ")
    if nama.isalpha:
        break

print()
time.sleep(0.6)
print(f"Halo, {nama}! Versi CLI: v0.2.2")