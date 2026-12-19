import random

def releasemateri():
    print("PROGRAM LATIHAN MTK")
    print("=" * 45)
    print("       RINGKASAN MATEMATIKA TKA SMP")
    print("=" * 45)
    print("\n1. BILANGAN")
    print("- Operasi hitung: tambah, kurang, kali, bagi.")
    print("- Urutan operasi: kurung, pangkat, kali/bagi, tambah/kurang.")
    print("- Pecahan: samakan penyebut untuk tambah dan kurang.")
    print("- Perkalian pecahan: pembilang x pembilang.")
    print("- Pembagian pecahan: kalikan dengan kebalikan.")
    print("- Pangkat: 2^3 = 8.")
    print("- Akar: akar 144 = 12.")
    print("\n2. ALJABAR")
    print("- Aljabar menggunakan huruf sebagai variabel.")
    print("- 2x + 3x = 5x.")
    print("- 4a - 2a = 2a.")
    print("- Contoh: 3x + 5 = 20.")
    print("- 3x = 15, maka x = 5.")
    print("\n3. PERBANDINGAN DAN ARITMETIKA SOSIAL")
    print("- Perbandingan: A : B = a : b.")
    print("- Persentase = bagian / total x 100%.")
    print("- Untung = harga jual - harga beli.")
    print("- Rugi = harga beli - harga jual.")
    print("- Diskon = persentase diskon x harga awal.")
    print("- Harga akhir = harga awal - diskon.")
    print("\n4. BANGUN DATAR")
    print("- Persegi: L = s x s, K = 4 x s.")
    print("- Persegi panjang: L = p x l.")
    print("- Keliling persegi panjang = 2(p + l).")
    print("- Segitiga: L = 1/2 x alas x tinggi.")
    print("- Lingkaran: L = pi x r x r.")
    print("- Keliling lingkaran = 2 x pi x r.")
    print("- Jajar genjang: L = alas x tinggi.")
    print("- Trapesium: L = 1/2 x (a + b) x tinggi.")
    print("\n5. BANGUN RUANG")
    print("- Kubus: V = s x s x s.")
    print("- Balok: V = p x l x t.")
    print("- Tabung: V = pi x r x r x t.")
    print("- Kerucut: V = 1/3 x pi x r x r x t.")
    print("- Bola: V = 4/3 x pi x r x r x r.")
    print("- Prisma: V = luas alas x tinggi.")
    print("- Luas permukaan kubus = 6 x s x s.")
    print("\n6. TEOREMA PYTHAGORAS")
    print("- Rumus: c^2 = a^2 + b^2.")
    print("- Digunakan untuk mencari sisi segitiga siku-siku.")
    print("- Contoh: sisi 3 dan 4, sisi miring = 5.")
    print("- Tripel: 3,4,5 / 5,12,13 / 8,15,17.")
    print("\n7. STATISTIKA")
    print("- Mean = jumlah seluruh data / banyak data.")
    print("- Median = nilai tengah setelah diurutkan.")
    print("- Modus = nilai yang paling sering muncul.")
    print("- Contoh data: 2, 3, 3, 4, 8.")
    print("- Mean = 4, Median = 3, Modus = 3.")
    print("\n8. PELUANG")
    print("- Rumus: P(A) = n(A) / n(S).")
    print("- n(A) = banyak kejadian yang diinginkan.")
    print("- n(S) = seluruh kemungkinan.")
    print("- Peluang angka genap pada dadu = 3/6 = 1/2.")
    print("\n9. POLA BILANGAN")
    print("- 2, 4, 6, 8, 10 = bertambah 2.")
    print("- 3, 6, 12, 24 = dikali 2.")
    print("- 1, 4, 9, 16, 25 = bilangan kuadrat.")
    print("- Bilangan genap ke-n = 2n.")
    print("- Bilangan ganjil ke-n = 2n - 1.")
    print("\n10. PERSAMAAN GARIS LURUS")
    print("- Rumus: y = mx + c.")
    print("- m = gradien.")
    print("- c = titik potong sumbu Y.")
    print("- Gradien = (y2 - y1) / (x2 - x1).")
    print("\n" + "=" * 45)
    print("             SEMANGAT BELAJAR!")
    print("=" * 45)

def question1():
    mulaiq = input("mulai tes? (ya/tidak)")
    if mulaiq == "ya":
        mulaiq = True
        return mulaiq
    else:
        mulaiq = False
        return mulaiq

def question2():
    q2 = input("mau belajar? (ya/tidak)")
    if q2 == "ya":
        q2 = True
        return q2
    else:
        q2 = False
        return q2

def question3():
    exit = input("keluar? (ya/tidak)")
    if exit == "ya":
        exit = True
        return exit
    else:
        exit = False
        return exit

def soalr():
    data = [
        ("15 + 5 * 4", "35"),
        ("100 / 5", "20"),
        ("√169", "13"),
        ("2x + 6 = 16, x =", "5"),
        ("Luas persegi sisi 8", "64"),
        ("1/2 + 1/4", "3/4"),
        ("25% dari 400", "100"),
        ("Keliling persegi sisi 12", "48"),
        ("Volume kubus sisi 3", "27"),
        ("7 pangkat 2", "49"),
        ("Rata-rata 4, 6, 8, 10", "7"),
        ("Median 2, 4, 6, 8, 10", "6"),
        ("Peluang angka genap pada dadu", "1/2"),
        ("Pola 3, 6, 9, 12, ...", "15"),
        ("Sisi miring segitiga 3 dan 4", "5"),
        ("2 pangkat 3 + 4", "12"),
        ("Perbandingan 2:3, jumlah 50, bagian terbesar", "30"),
        ("Luas segitiga alas 12 tinggi 6", "36"),
        ("0.5 * 80", "40"),
        ("5x = 45, x =", "9")
    ]

    pertanyaan, kunci = random.choice(data)
    jawaban = input(pertanyaan + " = ")

    return jawaban.strip() == kunci

def rank(benar):
    if benar > 98:
        return "IMO"
    elif 90 <= benar <= 98:
        return "GLORY"
    elif 80 <= benar <= 89:
        return "HONOR"
    elif 70 <= benar <= 79:
        return "MYTHIC"
    elif 60 <= benar <= 69:
        return "LEGEND"
    elif 50 <= benar <= 59:
        return "EPIC"
    elif 40 <= benar <= 49:
        return "GM"
    elif 30 <= benar <= 39:
        return "Master"
    elif 20 <= benar <= 29:
        return "Elite"
    elif 10 <= benar <= 19:
        return "Warrior"

exit = False
print("WELCOME TO  MTK Pro EKSTEN smp edition lite")
while exit == False:
    mulai = question1()
    if mulai == True:
        print("tes dimulai")
        nilai = 0
        soalke = 1
        while soalke <11 :
            soal = soalr()
            if soal == True:
                nilai = nilai+10
            elif soal == False:
                nilai = nilai
            soalke = soalke+1
        print("AKURASI = ",nilai,"%")
        print("Rank kamu adalah",rank(nilai))
        
    elif mulai == False:
        belajar = question2()
        if belajar == True:
            releasemateri()
        elif belajar == False:
            exit = question3()
                

print("PROGRAM DIHENTIKAN")