import ast
import math
import re

TEXTOS = {
    "pt": {
        "titulo": "CALCULADORA PYTHON",
        "menu": (
            "1- Operações básicas\n"
            "2- Potência\n"
            "3- Raiz quadrada\n"
            "4- Expressão numérica\n"
            "5- Porcentagem\n"
            "6- Equações do 1° e 2° Grau\n"
            "7- Sair"
        ),
        "pedir_opcao": "Escolha 1 opção (digite somente o número): ",
        "caractere_invalido": "❌ Caractere inválido.",
        "sair": "Encerrando calculadora. Até mais!",
        "num1": "Escolha o primeiro número: ",
        "num2": "Agora escolha o segundo número: ",
        "num_invalido": "❌ Valor incompatível, digite somente números.",
        "ops_basicas": "1- Multiplicação\n2- Divisão\n3- Soma\n4- Subtração",
        "pedir_op_basica": "Escolha uma operação (1 a 4): ",
        "op_invalida_1_4": "❌ Resposta inválida. Escolha entre 1 e 4.",
        "inteiro_invalido": "❌ Digite apenas um número inteiro válido.",
        "div_zero": "❌ Não é possível dividir por zero.",
        "base": "Escolha o número a ser elevado: ",
        "expoente": "Agora, escolha o expoente: ",
        "raiz_num": "Escolha o número para calcular a raiz quadrada: ",
        "raiz_negativa": "❌ Não existe raiz quadrada real de número negativo.",
        "expressao_in": "Digite a expressão numérica: ",
        "expr_erro": "❌ Expressão inválida ou não suportada: ",
        "pct_menu": (
            "1- Porcentagem de um número (X% de Y)\n"
            "2- Aumentar um número em X%\n"
            "3- Diminuir um número em X%"
        ),
        "pedir_pct_op": "Escolha uma opção (1 a 3): ",
        "pct_op_invalida": "❌ Escolha entre 1 e 3.",
        "pct_valor": "Digite a porcentagem (%): ",
        "pct_base": "Digite o número base: ",
        "eq_menu": "1- Equação do 1° Grau (ex: 2x + 4 = 10)\n2- Equação do 2° Grau (ex: x² - 5x + 6 = 0)",
        "pedir_eq_op": "Escolha uma das opções (1 ou 2): ",
        "eq1_in": "Digite a equação do 1° grau (ex: 2x + 4 = 10): ",
        "eq1_formato": "❌ Use uma equação com '=' e 'x' (ex: 2x + 4 = 10).",
        "eq1_zero": "❌ Coeficiente de x é zero; não é equação do 1° grau.",
        "eq2_a": "Digite o coeficiente a (x²): ",
        "eq2_b": "Digite o coeficiente b (x): ",
        "eq2_c": "Digite o termo independente c: ",
        "eq2_a_zero": "❌ Em equação do 2° grau, 'a' deve ser diferente de zero.",
        "eq2_sem_real": "❌ Delta negativo ({:.2f}): sem raízes reais.",
        "eq2_uma_raiz": "✅ Delta = 0. Raiz única: x = {:.2f}",
        "eq2_duas_raizes": "✅ Delta = {:.2f}. Raízes: x1 = {:.2f} e x2 = {:.2f}",
        "resultado": "✅ O seu resultado é {:.2f}",
    },
    "en": {
        "titulo": "PYTHON CALCULATOR",
        "menu": (
            "1- Basic operations\n"
            "2- Power\n"
            "3- Square root\n"
            "4- Numeric expression\n"
            "5- Percentage\n"
            "6- Linear and Quadratic Equations\n"
            "7- Exit"
        ),
        "pedir_opcao": "Choose 1 option (number only): ",
        "caractere_invalido": "❌ Invalid character.",
        "sair": "Closing calculator. See you!",
        "num1": "Choose the first number: ",
        "num2": "Now choose the second number: ",
        "num_invalido": "❌ Invalid value, enter numbers only.",
        "ops_basicas": "1- Multiplication\n2- Division\n3- Addition\n4- Subtraction",
        "pedir_op_basica": "Choose an operation (1 to 4): ",
        "op_invalida_1_4": "❌ Invalid choice. Pick between 1 and 4.",
        "inteiro_invalido": "❌ Enter a valid integer only.",
        "div_zero": "❌ Cannot divide by zero.",
        "base": "Choose the base number: ",
        "expoente": "Now choose the exponent: ",
        "raiz_num": "Choose the number for the square root: ",
        "raiz_negativa": "❌ Real square root does not exist for negative numbers.",
        "expressao_in": "Enter the numeric expression: ",
        "expr_erro": "❌ Invalid or unsupported expression: ",
        "pct_menu": (
            "1- Percentage of a number (X% of Y)\n"
            "2- Increase a number by X%\n"
            "3- Decrease a number by X%"
        ),
        "pedir_pct_op": "Choose an option (1 to 3): ",
        "pct_op_invalida": "❌ Choose between 1 and 3.",
        "pct_valor": "Enter the percentage (%): ",
        "pct_base": "Enter the base number: ",
        "eq_menu": "1- Linear Equation (e.g., 2x + 4 = 10)\n2- Quadratic Equation (e.g., x^2 - 5x + 6 = 0)",
        "pedir_eq_op": "Choose an option (1 or 2): ",
        "eq1_in": "Enter the linear equation (e.g., 2x + 4 = 10): ",
        "eq1_formato": "❌ Include '=' and 'x' (e.g., 2x + 4 = 10).",
        "eq1_zero": "❌ Coefficient of x is zero; not a linear equation.",
        "eq2_a": "Enter coefficient a (x²): ",
        "eq2_b": "Enter coefficient b (x): ",
        "eq2_c": "Enter constant term c: ",
        "eq2_a_zero": "❌ For a quadratic equation, 'a' must not be zero.",
        "eq2_sem_real": "❌ Negative discriminant ({:.2f}): no real roots.",
        "eq2_uma_raiz": "✅ Discriminant = 0. Single root: x = {:.2f}",
        "eq2_duas_raizes": "✅ Discriminant = {:.2f}. Roots: x1 = {:.2f} and x2 = {:.2f}",
        "resultado": "✅ Your result is {:.2f}",
    },
}


def ler_float(prompt, msg_erro):
    while True:
        try:
            return float(input(prompt).replace(",", ".").strip())
        except ValueError:
            print(msg_erro)


def ler_int_opcoes(prompt, opcoes, msg_op_invalida, msg_int_invalido):
    while True:
        try:
            val = int(input(prompt).strip())
            if val in opcoes:
                return val
            print(msg_op_invalida)
        except ValueError:
            print(msg_int_invalido)


def avaliar_expressao(expr_str, t):
    limpa = expr_str.replace(",", ".").replace("^", "**").strip()
    arvore = ast.parse(limpa, mode="eval")

    def calcular(no):
        if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
            return no.value
        if isinstance(no, ast.BinOp):
            esq = calcular(no.left)
            dir_ = calcular(no.right)
            if isinstance(no.op, ast.Add):
                return esq + dir_
            if isinstance(no.op, ast.Sub):
                return esq - dir_
            if isinstance(no.op, ast.Mult):
                return esq * dir_
            if isinstance(no.op, ast.Div):
                if dir_ == 0:
                    raise ZeroDivisionError(t["div_zero"])
                return esq / dir_
            if isinstance(no.op, ast.Pow):
                return esq ** dir_
            if isinstance(no.op, ast.FloorDiv):
                if dir_ == 0:
                    raise ZeroDivisionError(t["div_zero"])
                return esq // dir_
            if isinstance(no.op, ast.Mod):
                if dir_ == 0:
                    raise ZeroDivisionError(t["div_zero"])
                return esq % dir_
        if isinstance(no, ast.UnaryOp):
            op_val = calcular(no.operando)
            if isinstance(no.op, ast.USub):
                return -op_val
            if isinstance(no.op, ast.UAdd):
                return +op_val
        raise ValueError(t["expr_erro"] + expr_str)

    return calcular(arvore.body)


def extrair_coef_x(lado, t):
    """Soma termos com 'x' e constantes numéricas em um lado da equação (ex: '2x + 4 - x')."""
    s = lado.replace(" ", "").replace("²", "^2")
    # Garante sinal explícito antes de cada termo
    if not s.startswith(("+", "-")):
        s = "+" + s
    termos = re.findall(r"[+-][^+-]+", s)
    if "".join(termos) != s:
        raise ValueError(t["eq1_formato"])

    coef_x = 0.0
    constante = 0.0
    for termo in termos:
        if "x" in termo:
            parte_x = termo.replace("x", "", 1)
            if parte_x in ("", "+"):
                coef_x += 1.0
            elif parte_x == "-":
                coef_x -= 1.0
            else:
                coef_x += float(parte_x.replace(",", "."))
        else:
            constante += float(termo.replace(",", "."))
    return coef_x, constante


def resolver_equacao_1_grau(eq_str, t):
    if "=" not in eq_str or "x" not in eq_str.lower():
        print(t["eq1_formato"])
        return None
    partes = eq_str.lower().split("=")
    if len(partes) != 2:
        print(t["eq1_formato"])
        return None

    try:
        cx_esq, c_esq = extrair_coef_x(partes[0], t)
        cx_dir, c_dir = extrair_coef_x(partes[1], t)
    except ValueError:
        print(t["eq1_formato"])
        return None

    # cx_esq * x + c_esq = cx_dir * x + c_dir  =>  (cx_esq - cx_dir) * x = c_dir - c_esq
    a = cx_esq - cx_dir
    b = c_dir - c_esq
    if a == 0:
        print(t["eq1_zero"])
        return None
    return b / a


def resolver_equacao_2_grau(t):
    a = ler_float(t["eq2_a"], t["num_invalido"])
    if a == 0:
        print(t["eq2_a_zero"])
        return None
    b = ler_float(t["eq2_b"], t["num_invalido"])
    c = ler_float(t["eq2_c"], t["num_invalido"])

    delta = (b ** 2) - (4 * a * c)
    if delta < 0:
        print(t["eq2_sem_real"].format(delta))
        return None
    if delta == 0:
        x = -b / (2 * a)
        print(t["eq2_uma_raiz"].format(x))
        return x

    raiz_delta = math.sqrt(delta)
    x1 = (-b + raiz_delta) / (2 * a)
    x2 = (-b - raiz_delta) / (2 * a)
    print(t["eq2_duas_raizes"].format(delta, x1, x2))
    return x1


def escolher_idioma():
    while True:
        print("1 - Português")
        print("2 - English")
        escolha = input("> ").strip()
        if escolha == "1":
            return "pt"
        if escolha == "2":
            return "en"
        print("❌ 1 ou 2 / 1 or 2\n")


def rodar_calculadora():
    lang = escolher_idioma()
    t = TEXTOS[lang]

    print("\n┌" + "─" * 34 + "┐")
    print("|" + t["titulo"].center(34) + "|")
    print("└" + "─" * 34 + "┘")

    while True:
        resultado = None
        print("\n" + t["menu"])
        print("=" * 34)
        resposta1 = input(t["pedir_opcao"]).strip()
        print("")

        if resposta1 == "7":
            print(t["sair"])
            break

        if len(resposta1) != 1 or resposta1 not in ("1", "2", "3", "4", "5", "6"):
            print(t["caractere_invalido"])
            continue

        if resposta1 == "1":
            num1 = ler_float(t["num1"], t["num_invalido"])
            print("=" * 30)
            num2 = ler_float(t["num2"], t["num_invalido"])
            print("=" * 30)

            print(t["ops_basicas"])
            op = ler_int_opcoes(
                t["pedir_op_basica"],
                (1, 2, 3, 4),
                t["op_invalida_1_4"],
                t["inteiro_invalido"],
            )
            if op == 1:
                resultado = num1 * num2
            elif op == 2:
                if num2 == 0:
                    print(t["div_zero"])
                else:
                    resultado = num1 / num2
            elif op == 3:
                resultado = num1 + num2
            elif op == 4:
                resultado = num1 - num2

        elif resposta1 == "2":
            num1 = ler_float(t["base"], t["num_invalido"])
            print("=" * 30)
            num2 = ler_float(t["expoente"], t["num_invalido"])
            print("=" * 30)
            resultado = num1 ** num2

        elif resposta1 == "3":
            num1 = ler_float(t["raiz_num"], t["num_invalido"])
            if num1 < 0:
                print(t["raiz_negativa"])
            else:
                resultado = math.sqrt(num1)

        elif resposta1 == "4":
            expr = input(t["expressao_in"])
            print("=" * 30)
            try:
                resultado = avaliar_expressao(expr, t)
            except Exception as e:
                print(f"{t['expr_erro']}{e}")

        elif resposta1 == "5":
            print(t["pct_menu"])
            pct_op = ler_int_opcoes(
                t["pedir_pct_op"],
                (1, 2, 3),
                t["pct_op_invalida"],
                t["inteiro_invalido"],
            )
            pct = ler_float(t["pct_valor"], t["num_invalido"])
            base = ler_float(t["pct_base"], t["num_invalido"])

            if pct_op == 1:
                resultado = (pct / 100) * base
            elif pct_op == 2:
                resultado = base + ((pct / 100) * base)
            elif pct_op == 3:
                resultado = base - ((pct / 100) * base)

        elif resposta1 == "6":
            print(t["eq_menu"])
            eq_op = input(t["pedir_eq_op"]).strip()
            if eq_op == "1":
                eq_str = input(t["eq1_in"])
                resultado = resolver_equacao_1_grau(eq_str, t)
            elif eq_op == "2":
                resultado = resolver_equacao_2_grau(t)
            else:
                print(t["caractere_invalido"])

        if resultado is not None:
            print("\n" + t["resultado"].format(resultado))


if __name__ == "__main__":
    rodar_calculadora()
