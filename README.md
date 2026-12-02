# CyberSec CLI Toolkit v1.0

Python dasturlash tilining asosiy konstruksiyalari (`while`, `for`, `if/elif/else`, `f-string`) yordamida yaratilgan kiberxavfsizlik va tarmoq diagnostikasi uchun interaktiv konsol utilitasi. Hech qanday tashqi kutubxonalarni talab qilmaydi.

## Asosiy imkoniyatlari

1. **Parol Tahlilchisi (Password Analyzer):**
   - Parol tarkibidagi harflar, raqamlar va maxsus belgilarni bittalab hisoblaydi.
   - Uzunlik va belgilar xilma-xilligiga qarab parol mustahkamligini (`ZAIF`, `O'RTACHA`, `KUCHLI`) baholaydi.
2. **4 xonali PIN Brute-Force Simulyatori:**
   - `0000` dan `9999` gacha bo'lgan barcha kombinatsiyalarni sikl orqali tekshirib, faqat raqamlardan iborat qisqa parollarning zaifligini amalda ko'rsatadi.
3. **Tarmoq Port Skaneri Simulyatori:**
   - Ko'rsatilgan portlar diapazonini skanerlab, asosiy tarmoq xizmatlarini (`FTP - 21`, `SSH - 22`, `HTTP - 80`, `HTTPS - 443`) aniqlaydi.

## O'rnatish va ishga tushirish

Kompyuteringizda **Python 3.x** o'rnatilgan bo'lishi kifoya.

```bash
git clone [https://github.com/sodiqjonsapayev2001-maker/cybersec-cli-toolkit.git](https://github.com/sodiqjonsapayev2001-maker/cybersec-cli-toolkit.git)
cd cybersec-cli-toolkit
python cyber_toolkit.py
