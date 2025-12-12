# MITM Chat Controller

## 🇺🇸 English Description

A complete educational Man‑In‑The‑Middle (MITM) simulation toolkit with GUI, featuring message interception, decryption, modification, re‑encryption, and bidirectional flow visualization.

## 🇮🇷 توضیح فارسی

یک ابزار آموزشی کامل برای شبیه‌سازی حمله «مرد میانی» با رابط گرافیکی، قابلیت شنود، رمزگشایی، تغییر پیام، رمزگذاری دوباره و نمایش گرافیکی جریان پیام.

---

# 🚀 Features | ویژگی‌ها

* Intercept A→B and B→A messages

* XOR educational encryption/decryption

* Optional message‑modification callback

* Real‑time visualization in GUI

* Fully multithreaded & queue‑based

* Pure Python, zero external network libs

* شنود پیام‌های A→B و B→A

* رمزگذاری/رمزگشایی XOR آموزشی

* قابلیت تغییر پیام قبل از ارسال

* نمایش لحظه‌ای مراحل در GUI

* چندرشته‌ای و مبتنی بر صف

* بدون وابستگی شبکه‌ای خارجی

---

# 📁 Project Structure | ساختار پروژه

```
MITM Chat Controller/
│
├── mitm.py          # موتور شنود و پردازش MITM
├── victim_a.py      # کلاینت A (ارسال‌کننده)
├── victim_b.py      # کلاینت B (گیرنده)
├── gui.py           # رابط گرافیکی کامل
│
└── README.md        # این فایل
```

---

# 🧩 Requirements | نیازمندی‌ها

* Python 3.10+
* tkinter (built‑in)
* threading / queue (built‑in)
* No external dependencies

---

# 🖥️ Usage | نحوه اجرا

**Run the GUI:**

```bash
python gui.py
```

**Run standalone MITM engine test:**

```bash
python mitm.py
```

---

# 🔍 How It Works | نحوه عملکرد

## 1. XOR Encryption

Messages are XOR‑encrypted with a repeating key.

پیام‌ها با یک کلید تکرارشونده XOR رمزگذاری می‌شوند.

## 2. MITM Flow

1. A sends → encrypted
2. MITM intercepts
3. decrypt → modify → encrypt
4. forward to B

۱. پیام رمز شده از A می‌رسد
۲. MITM شنود می‌کند
۳. رمزگشایی → تغییر → رمزگذاری
۴. ارسال به B

## 3. GUI Visualization

Every stage (encrypted_in, decrypted, modified, encrypted_out) is displayed with animations.

تمام مراحل با انیمیشن در GUI نمایش داده می‌شود.

---

# 📜 Full Source Code Included

✔️ mitm.py
✔️ client_a.py
✔️ client_b.py
✔️ gui.py
(تمام کدها در کنار این README قرار دارند.)

---

# ⚠️ Security Warning | هشدار امنیتی

این یک ابزار **آموزشی** است و برای مقاصد واقعی امنیتی یا حمله استفاده نشود. الگوریتم XOR ناامن است.

This project is **educational only**. XOR is not cryptographically secure.

---

# 🛣️ Roadmap | نقشه‌راه

* Add TLS MITM simulation
* Add packet timeline view
* Add logging panel
* Add save/load sessions

---

# 📄 License | لایسنس

MIT License

---

# ✨ Author | نویسنده

**Mahdi Zebardast Barzin**
MITM Chat Controller
