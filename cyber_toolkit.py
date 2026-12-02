print("=== CYBERSEC CLI TOOLKIT v1.0 ===")

while True:
    print("\n--- ASOSIY MENYU ---")
    print("1. Parol mustahkamligini tekshirish")
    print("2. 4 xonali PIN Brute-Force simulyatori")
    print("3. Tarmoq portlarini skanerlash")
    print("0. Chiqish")

    tanlov = input("\nBo'limni tanlang (0-3): ")

    # 1-BO'LIM: PAROL TAHLILCHISI
    if tanlov == "1":
        parol = input("Tekshirish uchun parol kiriting: ")
        harflar = 0
        raqamlar = 0
        maxsus = 0

        for belgi in parol:
            if belgi.isalpha():
                harflar += 1
            elif belgi.isdigit():
                raqamlar += 1
            else:
                maxsus += 1

        print(f"\nTahlil natijasi (Uzunligi: {len(parol)} belgi):")
        print(f"- Harflar: {harflar} ta")
        print(f"- Raqamlar: {raqamlar} ta")
        print(f"- Maxsus belgilar: {maxsus} ta")

        if len(parol) >= 8 and harflar > 0 and raqamlar > 0 and maxsus > 0:
            print("Holat: [KUCHLI] — Xavfsizlik talablariga to'liq javob beradi.")
        elif len(parol) >= 6 and (harflar > 0 and raqamlar > 0):
            print("Holat: [O'RTACHA] — Maxsus belgi (@, #, !) qo'shish tavsiya etiladi.")
        else:
            print("Holat: [ZAIF] — Bu parolni buzish juda oson!")

    # 2-BO'LIM: PIN BRUTE-FORCE SIMULYATORI
    elif tanlov == "2":
        pin = input("4 xonali raqamli PIN kiriting (masalan, 0428): ")

        if len(pin) == 4 and pin.isdigit():
            print("Hujum simulyatsiyasi boshlandi...")
            for urinish in range(10000):
                # Sonni 4 xonali matnga aylantiramiz (masalan: 5 -> "0005")
                taxmin = f"{urinish:04d}"
                if taxmin == pin:
                    print(f"[TOPILDI!] PIN-kod: {taxmin} | Jami urinishlar: {urinish + 1} ta")
                    break
        else:
            print("Xato: Faqat 4 ta raqam kiriting!")

    # 3-BO'LIM: PORT SKANER SIMULYATORI
    elif tanlov == "3":
        boshlangich = int(input("Boshlang'ich port raqami (masalan, 20): "))
        oxirgi = int(input("Oxirgi port raqami (masalan, 85): "))

        print(f"\n{boshlangich} dan {oxirgi} gacha bo'lgan portlar tekshirilmoqda...")
        for port in range(boshlangich, oxirgi + 1):
            if port == 21:
                print(f"Port {port}: OCHIQ — FTP (Fayl almashish protokoli)")
            elif port == 22:
                print(f"Port {port}: OCHIQ — SSH (Masofaviy boshqaruv)")
            elif port == 80:
                print(f"Port {port}: OCHIQ — HTTP (Veb-trafik)")
            elif port == 443:
                print(f"Port {port}: OCHIQ — HTTPS (Shifrlangan veb-trafik)")

        print("Skanerlash yakunlandi.")

    # CHIQISH
    elif tanlov == "0":
        print("Dastur yakunlandi. Xavfsiz bo'ling!")
        break

    else:
        print("Noto'g'ri buyruq! Iltimos, 0 dan 3 gacha son tanlang.")