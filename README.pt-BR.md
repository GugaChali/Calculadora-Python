<p align="center"><strong>🇧🇷 Português</strong> · <a href="https://github.com/GugaChali/Calculadora-Python/blob/main/README.md">🇺🇸 English</a></p>

[![Abrir calculadora](https://img.shields.io/badge/Abrir_calculadora-78E8D5?style=for-the-badge&logo=githubpages&logoColor=181717)](https://gugachali.github.io/Calculadora-Python/)

<div align="center">

# 🧮 Calculadora em Python

**Calculadora bilíngue para navegador e terminal.**

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/Status-Em_desenvolvimento-yellow?style=for-the-badge" alt="Em desenvolvimento" />
  <img src="https://img.shields.io/badge/Interface-Web_%2B_CLI-181717?style=for-the-badge&logo=windowsterminal&logoColor=white" alt="Interface de terminal" />
</p>

[Recursos](#-recursos) · [Como funciona](#-como-funciona) · [Tecnologias](#-tecnologias) · [Como executar](#-como-executar)

</div>

---

## 📱 Como usar

[Abra a calculadora](https://gugachali.github.io/Calculadora-Python/) ou abra `index.html` localmente. Use o botão no topo para alternar entre português e inglês. No terminal, escolha o idioma ao iniciar.

No celular, use as teclas da calculadora para montar uma expressão. Toque diretamente no campo se quiser abrir o teclado do celular. **AC** limpa os campos e **⌫** apaga um caractere ou a seleção.

## ✨ Recursos

| Modo | Exemplo na web | Resultado |
| --- | --- | --- |
| Expressão | `(12 + 3) × 2` | 30 |
| Raiz e potência | `√(81) + 2^3` | 17 |
| Porcentagem | Aumentar 200 em 15% | 230 |
| Equação de 1º grau | `2x + 4 = 10` | x = 3 |
| Equação de 2º grau | a = 1, b = −5, c = 6 | x = 3 ou x = 2 |

Em expressões, `%` calcula o resto da divisão. Para aumentos e descontos, use **Porcentagem**.

## ⚙️ Como funciona

A versão web usa HTML, CSS e JavaScript para calcular no navegador. A seguir, veja como funciona a versão em Python.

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

### Equações
A calculadora agrupa os termos em x e as constantes dos dois lados da igualdade. Para o segundo grau, calcula o discriminante de `ax² + bx + c = 0` e mostra as raízes reais.

## 🧰 Tecnologias

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,html,css,js" height="64" alt="Python, HTML, CSS, JavaScript" />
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
