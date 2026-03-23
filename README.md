# 🐍 Python Test Tizimi

O'quvchilar uchun to'liq bloklanuvchi Python quiz dasturi.  
Tkinter asosida, tashqi kutubxonalarsiz ishlaydi.

---

## 📁 Fayl Tuzilmasi

```
quiz_papka/
├── python_quiz.py     ← Asosiy dastur (UI, mantiq)
├── questions.py       ← Barcha savollar (shu yerdan o'zgartiring)
├── ishga_tushir.bat   ← Windows uchun ishga tushirish
├── ishga_tushir.sh    ← Linux / macOS uchun ishga tushirish
└── README.md          ← Ushbu fayl
```

> ⚠️ Barcha 4 ta fayl **bir papkada** bo'lishi shart.

---

## 🚀 Ishga Tushirish

### Windows
`ishga_tushir.bat` faylini **ikki marta bosing**.

### Linux / macOS
```bash
bash ishga_tushir.sh
```

### Qo'lda (terminal orqali)
```bash
python python_quiz.py
```

---

## 📋 Test Tuzilmasi

| Bo'lim | Savollar | Mavzu |
|--------|----------|-------|
| 1-qism | 60 ta | Python Asoslari |
| 2-qism | 20 ta | Kodli Savollar (IDE snippet bilan) |
| 3-qism | 22 ta | Interview Darajasidagi Savollar |
| **Jami** | **102 ta** | |

---

## 🔒 Xavfsizlik Xususiyatlari

Test davomida quyidagilar **bloklanadi:**

| Tugma / Kombinatsiya | Vazifasi |
|----------------------|----------|
| `Alt + Tab` | Dasturlar orasida o'tish |
| `Alt + F4` | Oynani yopish |
| `Win + Tab` | Virtual ish stollari ko'rinishi |
| `Win + Ctrl + D` | Yangi virtual ish stoli |
| `Win + D / L / E` | Ish stoliga o'tish / Qulflash |
| `Ctrl + Esc` | Start menyusi |
| `F1–F12` | Funksional tugmalar |
| `Escape`, `Tab` | Standart chiqish tugmalari |
| X (oynani yopish tugmasi) | Oynani yopishni bloklaydi |

### ✅ Testdan chiqish
Faqat bir yo'l bilan chiqish mumkin:

```
Alt + Shift + Enter
```

Test tugagandan so'ng **"Testdan Chiqish"** tugmasi ham paydo bo'ladi.

---

## 🎨 UI Xususiyatlari

- **To'liq ekran rejimi** — oyna chegaralari yo'q
- **O'ng panel** — barcha 102 savol navigatori:
  - 🟦 Ko'k — joriy savol
  - 🟩 Yashil — javob berilgan
  - ⬛ Kulrang — javob berilmagan
- **Vaqt hisoblagich** — sarflangan vaqt real vaqtda
- **Progress bar** — joriy qism rangi bilan
- **Kod snippetlar** — VS Code Dark+ uslubida syntax highlighting:
  - Satir raqamlari (gutter)
  - Kalit so'zlar, funksiyalar, stringlar, raqamlar ranglarda
  - Gorizontal scroll (uzun qatorlar uchun)

---

## ✏️ Savollarni O'zgartirish

Barcha savollar `questions.py` faylida joylashgan.

### Savol Formati

**Oddiy savol (kod snippetsiz):**
```python
{
    "q": "Savol matni bu yerga yoziladi?",
    "opts": ["A varianti", "B varianti", "C varianti", "D varianti"],
    "ans": 1   # 0=A, 1=B, 2=C, 3=D
},
```

**Kod snippetli savol:**
```python
{
    "q": "Quyidagi kod nima chiqaradi?",
    "code": "x = [1, 2, 3]\nprint(len(x))",
    "opts": ["2", "3", "4", "Error"],
    "ans": 1   # to'g'ri javob: B) 3
},
```

### Muhim Qoidalar

| Maydon | Tavsif |
|--------|--------|
| `"q"` | Savol matni. `\n` bilan yangi qatorda ko'rsatiladi |
| `"code"` | Ixtiyoriy. Python kodi, `\n` bilan qatorlar bo'linadi |
| `"opts"` | Aynan 4 ta variant bo'lishi shart |
| `"ans"` | `0` = A, `1` = B, `2` = C, `3` = D |

### Yangi Savol Qo'shish

`questions.py` faylini matn muharririda oching va `QUESTIONS = [` ro'yxatiga yangi dict qo'shing:

```python
QUESTIONS = [
    # ... mavjud savollar ...

    # Yangi savolingiz:
    {
        "q": "Python dasturlash tili kim tomonidan yaratilgan?",
        "opts": ["James Gosling", "Guido van Rossum", "Bjarne Stroustrup", "Dennis Ritchie"],
        "ans": 1
    },
]
```

### Bo'limlar Chegarasi

Hozirgi bo'lim chegaralari `python_quiz.py` faylida:

```python
SEC = [
    (0,  60, '1-qism', '#6366f1', 'Python Asoslari'),
    (60, 80, '2-qism', '#0ea5e9', 'Kodli Savollar'),
    (80, TOTAL_QUESTIONS, '3-qism', '#f59e0b', 'Interview Darajasi'),
]
```

Savollar qo'shilganda `TOTAL_QUESTIONS` avtomatik yangilanadi.

---

## 🏆 Baholash Tizimi

| Ball | Baho |
|------|------|
| 90% – 100% | A'LO ⭐⭐⭐ |
| 75% – 89%  | YAXSHI ⭐⭐ |
| 60% – 74%  | QONIQARLI ⭐ |
| 0% – 59%   | QONIQARSIZ |

---

## 💻 Talablar

| Talab | Minimum |
|-------|---------|
| Python | 3.8+ |
| tkinter | Python bilan birga keladi (Windows/Mac) |
| Linux uchun | `sudo apt install python3-tk` |
| Qo'shimcha kutubxona | **Kerak emas** |

---

## 🐛 Muammolar va Yechimlar

**"questions.py fayli topilmadi" xatosi:**
→ Barcha fayllar bir papkada ekanini tekshiring.

**"tkinter topilmadi" xatosi (Linux):**
```bash
sudo apt install python3-tk      # Ubuntu/Debian
sudo dnf install python3-tkinter # Fedora
```

**Ekran to'liq ko'rinmaydi:**
→ Python 3.8+ versiyasini o'rnating.

**Test ochilmaydi:**
→ Terminal orqali ishga tushirib xato xabarini ko'ring:
```bash
python python_quiz.py
```
