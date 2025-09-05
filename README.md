# 🔐 Password Strength Checker | Aatheka Abdul Kadar

A simple Python-based **Password Strength Checker** that evaluates a password’s strength based on common security practices and provides suggestions for improvement.

---

## ⚙️ Features

- Checks if a password:
  - ✅ Is at least **8 characters long**
  - ✅ Contains **lowercase letters**
  - ✅ Contains **uppercase letters**
  - ✅ Contains **numbers**
  - ✅ Contains **special characters** (e.g., `! @ # $ % ^ & *`)
- Scores the password on a scale of **Weak**, **Medium**, or **Strong**
- Provides **feedback and suggestions** to make weak passwords stronger
- Simple **command-line interface**

---

## 🧠 How It Works

The program uses **regular expressions** (`re` module) to check for the presence of:
- Lowercase letters `[a-z]`
- Uppercase letters `[A-Z]`
- Numbers `\d`
- Special characters `[!@#$%^&*(),.?":{}|<>]`

It then assigns a **score from 0 to 5**, depending on how many conditions are met:
- **🟢 Strong Password!** → All 5 conditions met
- **🟡 Medium Strength** → At least 3 conditions met
- **🔴 Weak Password!** → Less than 3 conditions met

---

## 📦 Requirements

- Python 3.x (no external libraries required)

---

## ▶️ Usage

1. Save the script as `password_checker.py`
2. Run the program:

```bash
python password_checker.py
```
3. Enter a password to test when prompted.
