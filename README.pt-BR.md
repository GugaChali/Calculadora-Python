<p align="center"><strong>🇧🇷 Português</strong> · <a href="https://github.com/GugaChali/Calculadora-Python/blob/main/README.md">🇺🇸 English</a></p>

<div align="center">

# 🧮 Calculadora em Python

**Uma calculadora de terminal criada do zero em Python.**

Um projeto para praticar operações matemáticas, recursão, validação de entradas e análise de expressões com árvores de sintaxe abstrata.

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/Status-Em_desenvolvimento-yellow?style=for-the-badge" alt="Em desenvolvimento" />
  <img src="https://img.shields.io/badge/Interface-CLI-181717?style=for-the-badge&logo=windowsterminal&logoColor=white" alt="Interface de terminal" />
</p>

[Recursos](#-recursos) · [Como funciona](#-como-funciona) · [Tecnologias](#-tecnologias) · [Como executar](#-como-executar)

</div>

---

## 📌 Sobre

Desenvolvi esta calculadora interativa para praticar programação em Python e resolução de problemas. Além da aritmética básica, o projeto explora avaliação recursiva, tratamento de exceções, validação de entradas e análise manual de texto. Vou ampliando os recursos conforme aprendo novos conceitos.

## ✨ Recursos

| Recurso | Descrição | Estado |
| :--- | :--- | :---: |
| ➕ **Operações básicas** | Soma, subtração, multiplicação e divisão | 🟢 |
| ⚡ **Potenciação** | Cálculo de potências com `**` | 🟢 |
| √ **Raiz quadrada** | Cálculo com o módulo `math` | 🟡 |
| 🧮 **Expressões** | Avaliação recursiva com AST | 🟢 |
| 📊 **Porcentagens** | Cálculos percentuais, aumentos e descontos | 🟢 |
| 📐 **Equações de primeiro grau** | Análise inicial e extração de coeficientes | 🚧 |
| 📈 **Equações de segundo grau** | Resolução de equações | ⏳ |

<sub>🟢 Implementado · 🟡 Precisa de melhorias · 🚧 Em desenvolvimento · ⏳ Planejado</sub>

## ⚙️ Como funciona

### Árvores de sintaxe abstrata (AST)
O módulo `ast` do Python transforma cada expressão em uma árvore. A calculadora percorre essa árvore recursivamente e executa as operações aceitas sem usar `eval()`.

| Operador | Operação |
| :---: | :--- |
| `+` | Adição |
| `-` | Subtração |
| `*` | Multiplicação |
| `/` | Divisão |
| `**` | Potenciação |
| `//` | Divisão com arredondamento para baixo |
| `%` | Resto da divisão |
| `+x` / `-x` | Sinais unários positivo e negativo |

### Validação e tratamento de erros
Laços de validação e blocos `try/except` permitem tentar de novo quando um número ou uma opção do menu é inválido.

### Porcentagens
Você pode calcular uma porcentagem de um valor, aplicar um aumento ou calcular um desconto.

### Análise de equações
O módulo de primeiro grau percorre os caracteres da expressão para identificar a variável e extrair coeficientes. A lógica de resolução está em desenvolvimento.

## 🧰 Tecnologias

<div align="center">
  <img src="https://skillicons.dev/icons?i=python" height="64" alt="Python" />
</div>

<br>

| Tecnologia | Uso |
| :--- | :--- |
| **Python 3** | Linguagem principal |
| **`math`** | Funções matemáticas |
| **`ast`** | Análise de expressões e percurso da árvore sintática |

---

## 🚀 Como executar

### Pré-requisitos
- Python 3.x
- Git

### 1. Clone o repositório
```bash
git clone https://github.com/GugaChali/Calculadora-Python.git
cd Calculadora-Python
```

### 2. Inicie a calculadora

```bash
python calculadora.py
```
