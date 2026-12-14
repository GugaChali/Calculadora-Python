<p align="center"><strong>🇺🇸 English</strong> · <a href="https://github.com/GugaChali/Calculadora-Python/blob/main/README.pt-BR.md">🇧🇷 Português</a></p>

[![Open calculator](https://img.shields.io/badge/Open_calculator-78E8D5?style=for-the-badge&logo=githubpages&logoColor=181717)](https://gugachali.github.io/Calculadora-Python/)

<div align="center">

# 🧮 Python Calculator

**A bilingual calculator for the browser and terminal.**

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/Status-In_Development-yellow?style=for-the-badge" alt="In development" />
  <img src="https://img.shields.io/badge/Interface-Web_%2B_CLI-181717?style=for-the-badge&logo=windowsterminal&logoColor=white" alt="Command-line interface" />
</p>

[Features](#-features) · [How It Works](#-how-it-works) · [Technologies](#-technologies) · [Getting Started](#-getting-started)

</div>

---

## 📱 How to use

[Open the calculator](https://gugachali.github.io/Calculadora-Python/) or open `index.html` locally. Switch between English and Portuguese at the top. In the terminal, choose your language at startup.

On mobile, use the calculator keypad to build an expression. Tap the input field directly to open your phone’s keyboard. **AC** clears the fields and **⌫** deletes a character or selection.

## ✨ Features

| Mode | Web example | Result |
| --- | --- | --- |
| Expression | `(12 + 3) × 2` | 30 |
| Square root and power | `√(81) + 2^3` | 17 |
| Percentage | Increase 200 by 15% | 230 |
| Linear equation | `2x + 4 = 10` | x = 3 |
| Quadratic equation | a = 1, b = −5, c = 6 | x = 3 or x = 2 |

In expressions, `%` returns the remainder. Use **Percentage** for increases and discounts.

## ⚙️ How It Works

The web version uses HTML, CSS and JavaScript to calculate in the browser. The sections below describe the Python implementation.

### Abstract Syntax Trees (AST)
One of the central technical features is the use of Python's `ast` module to parse mathematical expressions. Instead of relying on Python's built-in `eval()`, the calculator traverses the generated syntax tree recursively and evaluates supported operations.

**Currently supported operators:**

| Operator | Operation |
| :---: | :--- |
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `**` | Exponentiation |
| `//` | Floor division |
| `%` | Modulo |
| `+x` / `-x` | Unary plus and minus |

### Input validation and exception handling
The application uses `try/except` blocks and validation loops to handle invalid numerical inputs and menu selections, allowing users to retry instead of immediately terminating the program.

### Percentage calculations
The percentage module currently includes three modes:
- Percentage of a given number.
- Percentage increase.
- Percentage decrease (discount).

### Equations
The calculator collects x terms and constants on both sides. For quadratics, it computes the discriminant of `ax² + bx + c = 0` and reports real roots.

## 🧰 Technologies

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,html,css,js" height="64" alt="Python, HTML, CSS, JavaScript" />
</div>

<br>

| Technology | Purpose |
| :--- | :--- |
| **Python 3** | Main programming language |
| **`math`** | Mathematical functions |
| **`ast`** | Expression parsing and syntax tree traversal |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- Git

### 1. Clone the repository
```bash
git clone https://github.com/GugaChali/Calculadora-Python.git
cd Calculadora-Python
```

### 2. Start the calculator

```bash
python calculadora.py
```
