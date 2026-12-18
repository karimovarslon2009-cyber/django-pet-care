"""Uy hayvonlari parvarishi: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'pet-care',
 'title': 'Uy hayvonlari parvarishi',
 'category': 'It va mushuklar uchun gruming va mehmonxona',
 'color': '#129a90',
 'hero': 'Do‘stingiz toza, tarangan va xursand qaytadi',
 'description': 'It va mushuklarni yuvish, jun qirqish, tirnoq olish, tish tozalash va safar paytida qarab turish. Har bir hayvonga sabr bilan, '
                'qo‘rqitmasdan.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 09:00–20:00',
 'fonts': 'family=Baloo+2:wght@500;700;800',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Xizmatlar',
            'cta': 'Yozilish',
            'item': 'Yozilish',
            'contact': 'Gruming yoki mehmonxonaga yozilish',
            'contact_text': 'Hayvon turi, zoti yoki o‘lchami va qulay sanani yozing. Usta qo‘ng‘iroq qilib vaqtni tasdiqlaydi.',
            'catalog_text': 'Narx hayvon o‘lchamiga bog‘liq. Birinchi tashrifda 10% chegirma.',
            'details': 'Hayvon haqida',
            'submit': 'Yozilish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Emlash pasportini olib keling',
            'visit_text': 'Mehmonxonada qolish uchun emlashlar o‘z vaqtida bo‘lishi kerak.',
            'search': 'Yuvish, qirqish...',
            'note': ''},
 'items': [('Kompleks gruming', 'Yuvish, quritish, qirqish, tirnoq va quloq.', '250 000 so‘mdan', 'Gruming', '2 soat'),
           ('Gigiyenik yuvish', 'Yuvish va quritish.', '120 000 so‘mdan', 'Gruming', '1 soat'),
           ('Tirnoq olish', 'Ehtiyot bilan, tez.', '40 000 so‘m', 'Gruming', '15 daqiqa'),
           ('Tish tozalash', 'Ultratovushsiz, yumshoq usul.', '90 000 so‘m', 'Gruming', '30 daqiqa'),
           ('Mehmonxona', 'Alohida xona, sayr va ovqat.', '150 000 so‘m / kun', 'Mehmonxona', 'kun'),
           ('Uyga borib qarash', 'Ovqat berish, lotok, o‘yin.', '100 000 so‘m / tashrif', 'Mehmonxona', '1 soat')],
 'faq': [('Hayvonim qo‘rqoq, nima qilasiz?', 'Birinchi tashrifda tanishish uchun vaqt beramiz. Tinchlantiruvchi dori ishlatmaymiz.'),
         ('Mushukni ham qirqasizmi?', 'Ha, uzun junli mushuklarni qirqamiz. Ko‘pincha egasi yonida turadi.'),
         ('Mehmonxonada nima ovqat beriladi?', 'Uyda yeydigan ovqatini olib keling, rejimini saqlaymiz.')]}
