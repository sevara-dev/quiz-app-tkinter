# ============================================================
# SAVOLLAR MA'LUMOTLAR BAZASI  —  questions.py
#
# Har bir savol quyidagi maydonlardan iborat:
#   q    : savol matni (str)
#   code : (ixtiyoriy) IDE da ko'rsatiladigan Python snippet (str)
#   opts : [A, B, C, D] variantlar ro'yxati (list[str])
#   ans  : to'g'ri javob indeksi, 0-based (int)
#
# Yangi savol qo'shish uchun QUESTIONS ro'yxatiga dict qo'shing.
# Savollarni o'chirish, o'zgartirish yoki tartibini almashtirish
# mumkin — dastur o'zaro avtomatik moslanadi.
# ============================================================

QUESTIONS = [
    # ===== 1-QISM: Python Asoslari (60 ta savol) =====
    {"q": "PIP nima?", "opts": ["Python dasturlarini tahrirlovchi muhit", "Python uchun paket menejeri", "Ma'lumotlar bazasi boshqaruv tizimi", "Operatsion tizimning bir qismi"], "ans": 1},
    {"q": "Yangi kutubxonani o'rnatish uchun qaysi buyruq ishlatiladi?", "opts": ["pip download <package>", "python get <package>", "pip install <package>", "npm install <package>"], "ans": 2},
    {"q": "Virtual muhit (virtual environment) yaratishning asosiy maqsadi nima?", "opts": ["Dasturni tezroq ishlashini ta'minlash", "Har bir loyiha uchun paketlar va versiyalar to'qnashmasligini ta'minlash", "Kompyuter xotirasini tejash", "Kodni xavfsizroq yozish"], "ans": 1},
    {"q": "Windows tizimida virtual muhitni yaratish buyrug'i qaysi?", "opts": ["python -m venv myenv", "create venv myenv", "virtualenv start", "pip venv create"], "ans": 0},
    {"q": "pip freeze > requirements.txt buyrug'i nima vazifani bajaradi?", "opts": ["Kutubxonalarni o'chirib yuboradi", "Ishlayotgan virtual muhitdagi barcha paketlarni faylga yozadi", "Yangi kutubxonalarni o'rnatadi", "Python versiyasini yangilaydi"], "ans": 1},
    {"q": "Loyihaga kerakli barcha paketlarni requirements.txt faylidan avtomatik o'rnatish uchun qanday yoziladi?", "opts": ["pip install requirements.txt", "pip setup -f requirements.txt", "pip install -r requirements.txt", "python load requirements.txt"], "ans": 2},
    {"q": "HTTP protokoli nima?", "opts": ["Ma'lumotlarni shifrlash usuli", "Brauzer va server o'rtasida ma'lumot almashish protokoli", "Fayllarni saqlash tizimi", "Grafik interfeys yaratish vositasi"], "ans": 1},
    {"q": "HTTPS protokoli HTTP dan nima bilan farq qiladi?", "opts": ["U tezroq ishlaydi", "U SSL yoki TLS bilan himoyalangan (xavfsiz)", "U faqat rasmlar uchun ishlatiladi", "Hech qanday farqi yo'q"], "ans": 1},
    {"q": "Ma'lumotlarni ishonchli yetkazib berish (tasdiq olish orqali) qaysi protokolga tegishli?", "opts": ["UDP", "HTTP", "TCP", "DNS"], "ans": 2},
    {"q": "UDP protokoli asosan qachon ishlatiladi?", "opts": ["Elektron pochta yuborishda", "Real-vaqt xizmatlarida (video o'yinlar, video qo'ng'iroqlar)", "Bank tranzaksiyalarida", "Parollarni saqlashda"], "ans": 1},
    {"q": "requests.get() metodi nima uchun ishlatiladi?", "opts": ["Ma'lumotlar bazasini o'chirish uchun", "Serverdan ma'lumot olish (GET so'rovi) uchun", "Serverga yangi ma'lumot yuborish uchun", "Kompyuterni o'chirish uchun"], "ans": 1},
    {"q": "Serverdan qaytgan 200 status kodi nimani anglatadi?", "opts": ["Sahifa topilmadi", "Server xatosi", "So'rov muvaffaqiyatli bajarildi", "Kirish taqiqlangan"], "ans": 2},
    {"q": "Lug'at (Dictionary) qanday ko'rinishda bo'ladi?", "opts": ["Tartiblangan ro'yxat", "Kalit-qiymat (key-value) juftliklari kolleksiyasi", "Faqat raqamlardan iborat to'plam", "O'zgarmas elementlar to'plami"], "ans": 1},
    {"q": "shaxs = {'ism': 'Ali', 'yosh': 20}\nprint(shaxs['ism'])\n— natija nima?", "opts": ["20", "ism", "Ali", "Error"], "ans": 2},
    {"q": "To'plam (Set) ning asosiy xususiyati nima?", "opts": ["Elementlar takrorlanishi mumkin", "Elementlar har doim tartiblangan bo'ladi", "Faqat noyob (unikal) elementlardan iborat bo'ladi", "Indeks orqali murojaat qilish mumkin"], "ans": 2},
    {"q": "Setga yangi element qo'shish uchun qaysi metod ishlatiladi?", "opts": [".append()", ".add()", ".insert()", ".push()"], "ans": 1},
    {"q": "Lug'atdan barcha kalitlarni olish uchun qaysi metod ishlatiladi?", "opts": [".values()", ".items()", ".keys()", ".get()"], "ans": 2},
    {"q": "To'plamda ikki to'plamning kesishmasini topish operatori qaysi?", "opts": ["|", "&", "-", "^"], "ans": 1},
    {"q": "Funksiya ichida yaratilgan o'zgaruvchi qanday ko'lamga ega?", "opts": ["Global scope", "Local scope", "Built-in scope", "Static scope"], "ans": 1},
    {"q": "Funksiya ichidan global o'zgaruvchini o'zgartirish uchun qaysi kalit so'z ishlatiladi?", "opts": ["local", "outer", "global", "static"], "ans": 2},
    {"q": "Dekorator nima?", "opts": ["Dastur interfeysini bezovchi vosita", "Funksiyani argument sifatida qabul qilib, yangi funksiya qaytaruvchi funksiya", "Faqat matematik hisob-kitoblar uchun funksiya", "O'zgaruvchilar turini aniqlovchi operator"], "ans": 1},
    {"q": "Dekoratorni funksiyaga qo'llash uchun qaysi belgi ishlatiladi?", "opts": ["$", "#", "@", "&"], "ans": 2},
    {"q": "def salom(): return 'Salom'\nx = salom\nprint(x())\n— natija nima?", "opts": ["'Salom'", "Error", "x", "None"], "ans": 0},
    {"q": "Ichki funksiya tashqi funksiyaning o'zgaruvchilariga murojaat qila olishi nima deyiladi?", "opts": ["Encapsulation", "Enclosing scope", "Global access", "Recursion"], "ans": 1},
    {"q": "OOPning 4 ta asosiy tamoyili qaysilar?", "opts": ["Loop, Iteration, List, Tuple", "Inkapsulyatsiya, Meros olish, Polimorfizm, Abstraktsiya", "String, Int, Float, Boolean", "Function, Method, Class, Object"], "ans": 1},
    {"q": "Sinf (Class) bu - ...?", "opts": ["Tayyor dastur", "Obyektlar yaratish uchun andoza (qolip)", "Faqat ma'lumotlar ro'yxati", "Python kutubxonasi"], "ans": 1},
    {"q": "Sinf ichidagi __init__ metodining vazifasi nima?", "opts": ["Sinfni o'chirish", "Obyekt yaratilganda uning boshlang'ich xususiyatlarini aniqlash", "Matematik amallarni bajarish", "Kodni terminalga chiqarish"], "ans": 1},
    {"q": "Meros olish (Inheritance) nima?", "opts": ["Bir sinfning boshqa sinfdan xususiyat va metodlarni qabul qilishi", "Obyektni xotiradan o'chirish", "Bir xil nomli metodlarni turli sinflarda turlicha ishlashi", "Ma'lumotlarni yashirish"], "ans": 0},
    {"q": "Python-da xususiy (private) atribut yaratish uchun nomi qanday boshlanishi kerak?", "opts": ["_", "__", "$", "Katta harf"], "ans": 1},
    {"q": "Polimorfizm bu - ...?", "opts": ["Ma'lumotlarni bir turdan boshqasiga o'tkazish", "Bir xil interfeys orqali turli shakldagi obyektlar bilan ishlash", "Faqat meros olish", "Kodni qayta yozish"], "ans": 1},
    {"q": "super() funksiyasi nima uchun ishlatiladi?", "opts": ["Global o'zgaruvchilarga murojaat uchun", "Ota sinf (parent class) metodlariga murojaat qilish uchun", "Dasturni to'xtatish uchun", "Yangi sinf yaratish uchun"], "ans": 1},
    {"q": "class Mashina: pass\nm1 = Mashina()\nprint(type(m1))\n— natija nima?", "opts": ["<class 'Mashina'>", "<type 'object'>", "<Mashina object>", "Error"], "ans": 0},
    {"q": "try blokining vazifasi nima?", "opts": ["Xatoni majburan yuzaga keltirish", "Xato berishi mumkin bo'lgan kodni bajarishga harakat qilish", "Dasturni o'chirish", "Ma'lumotni chop etish"], "ans": 1},
    {"q": "except bloki qachon ishga tushadi?", "opts": ["Har doim", "Kodda xato (istisno) yuzaga kelganda", "Faqat dastur tugaganda", "Kod xatosiz ishlaganda"], "ans": 1},
    {"q": "finally bloki qachon bajariladi?", "opts": ["Faqat xato bo'lsa", "Faqat xato bo'lmasa", "Xato bo'lishi yoki bo'lmasligidan qat'iy nazar", "Hech qachon"], "ans": 2},
    {"q": "Foydalanuvchi son o'rniga harf kiritsa, qanday xato chiqadi?", "opts": ["ZeroDivisionError", "ValueError", "KeyError", "IndexError"], "ans": 1},
    {"q": "ZeroDivisionError xatosi qachon chiqadi?", "opts": ["Fayl topilmaganda", "Sonni nolga bo'lishga harakat qilganda", "Ro'yxat chegarasidan chiqqanda", "Kalit so'z xato bo'lganda"], "ans": 1},
    {"q": "Bir nechta xatolarni bitta try blokida ushlash mumkinmi?", "opts": ["Yo'q", "Ha, bir nechta except bloklari orqali", "Faqat Exception: orqali", "Faqat funksiyada"], "ans": 1},
    {"q": "for tsikli odatda nimalar ustida takrorlanish uchun ishlatiladi?", "opts": ["Faqat butun sonlar", "Ro'yxatlar, diapazonlar va to'plamlar", "Faqat bitta o'zgaruvchi", "Hech narsa"], "ans": 1},
    {"q": "range(1, 10, 2) qaysi sonlarni qaytaradi?", "opts": ["1, 2, 3, 4, 5, 6, 7, 8, 9, 10", "1, 3, 5, 7, 9", "1, 10, 2", "2, 4, 6, 8, 10"], "ans": 1},
    {"q": "while tsikli qachon to'xtaydi?", "opts": ["Shart False bo'lganda", "Shart True bo'lganda", "10 marta aylangandan keyin", "Dastur boshlanganda"], "ans": 0},
    {"q": "break operatorining vazifasi nima?", "opts": ["Tsiklni keyingi bosqichga o'tkazish", "Tsiklni butunlay to'xtatish", "Dasturni o'chirish", "Xatoni ushlash"], "ans": 1},
    {"q": "continue operatori nima qiladi?", "opts": ["Tsiklni to'xtatadi", "Joriy iteratsiyani o'tkazib yuborib, keyingisiga o'tadi", "Xatoni yuzaga keltiradi", "Tsiklni qaytadan boshlaydi"], "ans": 1},
    {"q": "Tsiklda else bloki qachon ishlaydi?", "opts": ["Har bir aylanishda", "Tsikl break bilan to'xtatilganda", "Tsikl muvaffaqiyatli yakunlanganda (break bo'lmasa)", "Hech qachon"], "ans": 2},
    {"q": "int va float o'rtasidagi farq nima?", "opts": ["int - haqiqiy son, float - butun son", "int - butun son, float - o'nlik (haqiqiy) son", "Hech qanday farqi yo'q", "int faqat musbat sonlar uchun"], "ans": 1},
    {"q": "int(17.89) natijasi nima bo'ladi?", "opts": ["18", "17.89", "17", "0"], "ans": 2},
    {"q": "Minimal qiymatni topish funksiyasi qaysi?", "opts": ["max()", "min()", "abs()", "low()"], "ans": 1},
    {"q": "in operatori nima vazifani bajaradi?", "opts": ["Yangi element qo'shadi", "Bir element boshqasining ichida ekanligini tekshiradi", "Sonlarni ko'paytiradi", "Ro'yxatni o'chiradi"], "ans": 1},
    {"q": "25_000_000 yozuvi Python-da qanday qabul qilinadi?", "opts": ["Xato", "25 million butun son", "String", "Float"], "ans": 1},
    {"q": "type() funksiyasi nima qaytaradi?", "opts": ["O'zgaruvchi qiymati", "O'zgaruvchi turi", "O'zgaruvchi nomi", "None"], "ans": 1},
    {"q": "Lambda funksiya nima?", "opts": ["Ko'p qatorli funksiya", "Nomsiz (anonim) bir qatorli funksiya", "Rekursiv funksiya", "Dekorator turi"], "ans": 1},
    {"q": "List Comprehension nima?", "opts": ["Ro'yxatni o'chirish", "Ro'yxat yaratishning qisqacha usuli", "Ro'yxatni saralash", "Ro'yxatni ko'chirish"], "ans": 1},
    {"q": "sorted() va .sort() o'rtasidagi farq nima?", "opts": ["Farqi yo'q", "sorted() yangi ro'yxat qaytaradi, .sort() o'zini o'zgartiradi", ".sort() yangi qaytaradi, sorted() o'zgartiradi", "Faqat sorted() ishlaydi"], "ans": 1},
    {"q": "None qiymat nima?", "opts": ["Nol soni", "Bo'sh string", "Qiymat yo'qligini bildiruvchi maxsus ob'ekt", "False qiymati"], "ans": 2},
    {"q": "Faylni o'qish uchun open() funksiyasida qaysi rejim ishlatiladi?", "opts": ["'w'", "'a'", "'r'", "'x'"], "ans": 2},
    {"q": "Faylni yopish nima uchun muhim?", "opts": ["Ma'lumotlar saqlanishi va xotira uchun", "Faylni o'chirib yuborish uchun", "Bu muhim emas", "Avtomatik yopilmaydi"], "ans": 0},
    {"q": "with open(...) as file: afzalligi nimada?", "opts": ["Kodni tezlashtiradi", "Faylni avtomatik yopilishini ta'minlaydi", "Faylni shifrlaydi", "Faqat CSV uchun"], "ans": 1},
    {"q": "CSV fayllar bilan ishlash uchun qaysi modul kerak?", "opts": ["os", "json", "csv", "math"], "ans": 2},
    {"q": "Tasodifiy son olish uchun qaysi modul ishlatiladi?", "opts": ["math", "random", "time", "sys"], "ans": 1},
    {"q": "import math\nmath.sqrt(25)\n— natija nima?", "opts": ["5.0", "25", "0", "Error"], "ans": 0},
    {"q": "Type Hints nima uchun kerak?", "opts": ["Majburiy bajarish uchun", "Kodni o'qilishi va xatolarni oldini olish uchun", "Versiyani o'zgartirish uchun", "Xotirani boshqarish"], "ans": 1},
    {"q": "os.path.exists('data.csv') nima qiladi?", "opts": ["Faylni yaratadi", "Mavjudligini tekshiradi", "O'chiradi", "Nomini o'zgartiradi"], "ans": 1},

    # ===== 2-QISM: Kodli Savollar (20 ta) =====
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "d = {'olma': 5, 'banan': 3}\nprint(d.get('nok', 0))",
        "opts": ["None", "0", "KeyError", "5"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "s = {1, 2, 2, 3, 3, 3}\nprint(len(s))",
        "opts": ["6", "3", "1", "2"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "x = 10\n\ndef f():\n    global x\n    x = 20\n\nf()\nprint(x)",
        "opts": ["10", "20", "Error", "None"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "def outer():\n    a = 5\n    def inner():\n        print(a)\n    inner()\n\nouter()",
        "opts": ["None", "Error", "5", "a"], "ans": 2
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "class M:\n    def __init__(self, m):\n        self.m = m\n\nobj = M('T')\nprint(obj.m)",
        "opts": ["M", "T", "m", "Error"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "class H:\n    def o(self):\n        return 'Ov'\n\nclass K(H):\n    def o(self):\n        return 'V'\n\nk = K()\nprint(k.o())",
        "opts": ["Ov", "V", "Ov V", "Error"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "class B:\n    def __init__(self):\n        self.__b = 100\n\nb = B()\nprint(b.__b)",
        "opts": ["100", "None", "AttributeError", "0"], "ans": 2
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "try:\n    s = 10 / 0\nexcept ZeroDivisionError:\n    print('X')\nfinally:\n    print('T')",
        "opts": ["X", "T", "X va T (ikkalasi)", "None"], "ans": 2
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "print(int(17.89))",
        "opts": ["17", "18", "17.89", "17.0"], "ans": 0
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "s = 'Python'\nprint('python' in s)",
        "opts": ["True", "False", "Error", "None"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "for i in range(1, 10, 3):\n    print(i, end=' ')",
        "opts": ["1 2 3", "1 4 7", "1 4 7 10", "3 6 9"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "i = 0\nwhile i < 5:\n    if i == 2:\n        break\n    print(i, end=' ')\n    i += 1",
        "opts": ["0 1", "0 1 2", "0 1 2 3 4", "2"], "ans": 0
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "for x in [1, 2, 3]:\n    if x == 2:\n        continue\n    print(x, end=' ')",
        "opts": ["1 2 3", "1 3", "2", "1"], "ans": 1
    },
    {
        "q": "Fayl avval 'X' matnini o'z ichiga olgan edi.\nKod ishlagandan so'ng faylda nima qoladi?",
        "code": "with open('t.txt', 'w') as f:\n    f.write('S')",
        "opts": ["SX", "XS", "S", "X"], "ans": 2
    },
    {
        "q": "deko dekoratori stringni UPPERCASE ga o'tkazadi.\nQuyidagi kod nima chiqaradi?",
        "code": "@deko\ndef s():\n    return 's'\n\nprint(s())",
        "opts": ["s", "S", "Error", "None"], "ans": 1
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "m = {'o': 1, 'a': 2}\ndel m['o']\nprint(len(m))",
        "opts": ["0", "1", "2", "KeyError"], "ans": 1
    },
    {
        "q": "Muvaffaqiyatli so'rov yuborildi.\nStatus kodi qanday bo'ladi?",
        "code": "import requests\n\nresponse = requests.get('https://example.com')\nprint(response.status_code)",
        "opts": ["404", "500", "200", "201"], "ans": 2
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "class O:\n    def __init__(self):\n        self.x = 10\n\nclass B(O):\n    def __init__(self):\n        super().__init__()\n        self.y = 20\n\nb = B()\nprint(b.x)",
        "opts": ["10", "20", "Error", "None"], "ans": 0
    },
    {
        "q": "Quyidagi kod nima chiqaradi?",
        "code": "n = 1_000_000\nprint(type(n))",
        "opts": ["<class 'str'>", "<class 'float'>", "<class 'int'>", "<class 'list'>"], "ans": 2
    },
    {
        "q": "x o'zgaruvchisi aniqlanmagan.\nQuyidagi kod nima chiqaradi?",
        "code": "try:\n    print(x)\nexcept Exception as e:\n    print('X')",
        "opts": ["NameError", "X", "x", "None"], "ans": 1
    },

    # ===== 3-QISM: Interview Darajasidagi Savollar (20 ta) =====
    {
        "q": "Mutable Default Arguments — quyidagi kod nima chiqaradi?",
        "code": "def f(a, l=[]):\n    l.append(a)\n    return l\n\nprint(f(1))\nprint(f(2))",
        "opts": ["[1]  [2]", "[1]  [1, 2]", "[1]  []", "Error"], "ans": 1
    },
    {"q": "MRO: D(B, C) meros olsa va x() metod hammasida bo'lsa, birinchi qayerdan olinadi?", "opts": ["A", "B", "C", "Error"], "ans": 1},
    {
        "q": "Closures — quyidagi kod nima chiqaradi?",
        "code": "f = [lambda x: x * i for i in range(3)]\nresult = [func(2) for func in f]\nprint(result)",
        "opts": ["[0, 2, 4]", "[4, 4, 4]", "[0, 0, 0]", "[2, 2, 2]"], "ans": 1
    },
    {
        "q": "'is' va '==' farqi — quyidagi kod nima chiqaradi?",
        "code": "a = [1]\nb = [1]\nprint(a == b, a is b)",
        "opts": ["True True", "True False", "False True", "False False"], "ans": 1
    },
    {"q": "Lug'at kaliti nima uchun list bo'la olmaydi?", "opts": ["Mutable (hashable emas)", "Faqat string bo'lishi shart", "Juda uzun", "Xato emas"], "ans": 0},
    {"q": "Qaysi HTTP metodi idempotent emas?", "opts": ["GET", "PUT", "DELETE", "POST"], "ans": 3},
    {"q": "nonlocal kalit so'zi nima uchun kerak?", "opts": ["Globalni o'zgartirish", "Tashqi funksiya o'zgaruvchisini o'zgartirish", "Localni o'chirish", "Static qilish"], "ans": 1},
    {"q": "functools.wraps nima uchun ishlatiladi?", "opts": ["Tezlik", "Metadata (nom, doc) saqlash", "Xato ushlash", "Global qilish"], "ans": 1},
    {"q": "Generatorlardan foydalanishning asosiy foydasi?", "opts": ["Tezlik", "Xotira tejash (lazy evaluation)", "Xavfsizlik", "Fayl yopish"], "ans": 1},
    {"q": "Obyekt yaratilishida birinchi qaysi metod ishlaydi?", "opts": ["__init__", "__new__", "__call__", "__str__"], "ans": 1},
    {"q": "Name Mangling: __kod ga qanday kiriladi?", "opts": ["obj.__kod", "obj._Class__kod", "obj.get_kod()", "Mumkin emas"], "ans": 1},
    {
        "q": "Python 3 da — quyidagi kod nima chiqaradi?",
        "code": "x = 100\n[x for x in range(5)]\nprint(x)",
        "opts": ["4", "5", "100", "Error"], "ans": 2
    },
    {
        "q": "Set XOR operatori — quyidagi kod nima chiqaradi?",
        "code": "a = {1, 2, 3}\nb = {3, 4, 5}\nprint(a ^ b)",
        "opts": ["{3}", "{1, 2, 4, 5}", "{1, 2, 3, 4, 5}", "{}"], "ans": 1
    },
    {"q": "try-except-else dagi else qachon ishlaydi?", "opts": ["Xato bo'lsa", "Xato bo'lmasa", "Har doim", "Faqat finallyda"], "ans": 1},
    {"q": "__call__ metodi obyektni nima qiladi?", "opts": ["O'chiradi", "Funksiya kabi chaqiriladigan qiladi", "Lug'at qiladi", "Iteratsiya"], "ans": 1},
    {"q": "O'rnatilgan paketlarni ko'rish buyrug'i?", "opts": ["pip list", "pip show", "pip freeze", "pip reqs"], "ans": 2},
    {"q": "REST: Statelessness nima?", "opts": ["Server eslab qoladi", "Server eslab qolmaydi (har so'rov to'liq)", "JSON ishlatish", "No DB"], "ans": 1},
    {"q": "classmethod birinchi argumenti?", "opts": ["self", "cls", "args", "None"], "ans": 1},
    {"q": "Xotiradan obyekt qachon o'chadi?", "opts": ["Stopda", "Reference count 0 bo'lsa", "10 min keyin", "del bilan darhol"], "ans": 1},
    {"q": "Context Manager (with) uchun qaysi metodlar kerak?", "opts": ["__init__/__del__", "__enter__/__exit__", "__open__/__close__", "__start__/__stop__"], "ans": 1},
]

TOTAL_QUESTIONS = len(QUESTIONS)
