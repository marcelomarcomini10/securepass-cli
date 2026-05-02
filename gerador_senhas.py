import argparse
import secrets
import string


def gerar_senha(
    tamanho=16,
    usar_maiusculas=True,
    usar_minusculas=True,
    usar_numeros=True,
    usar_especiais=True
):
    """
    Gera uma senha segura com base nos critérios informados pelo usuário.

    Parâmetros:
        tamanho (int): tamanho da senha a ser gerada.
        usar_maiusculas (bool): inclui letras maiúsculas.
        usar_minusculas (bool): inclui letras minúsculas.
        usar_numeros (bool): inclui números.
        usar_especiais (bool): inclui caracteres especiais.

    Retorna:
        str: senha gerada.
    """

    conjuntos = []

    if usar_maiusculas:
        conjuntos.append(string.ascii_uppercase)

    if usar_minusculas:
        conjuntos.append(string.ascii_lowercase)

    if usar_numeros:
        conjuntos.append(string.digits)

    if usar_especiais:
        conjuntos.append("!@#$%&*()-_=+[]{};:,.<>?/")

    if not conjuntos:
        raise ValueError("É necessário selecionar pelo menos um tipo de caractere.")

    if tamanho < len(conjuntos):
        raise ValueError(
            f"O tamanho da senha deve ser pelo menos {len(conjuntos)} "
            "para incluir todos os tipos de caracteres selecionados."
        )

    # Garante pelo menos um caractere de cada conjunto selecionado
    senha = [secrets.choice(conjunto) for conjunto in conjuntos]

    todos_caracteres = "".join(conjuntos)

    # Completa o restante da senha
    while len(senha) < tamanho:
        senha.append(secrets.choice(todos_caracteres))

    # Embaralha a senha de forma segura
    secrets.SystemRandom().shuffle(senha)

    return "".join(senha)


def gerar_multiplas_senhas(
    quantidade=1,
    tamanho=16,
    usar_maiusculas=True,
    usar_minusculas=True,
    usar_numeros=True,
    usar_especiais=True
):
    """
    Gera múltiplas senhas seguras.

    Retorna:
        list: lista de senhas geradas.
    """

    if quantidade < 1:
        raise ValueError("A quantidade de senhas deve ser pelo menos 1.")

    return [
        gerar_senha(
            tamanho=tamanho,
            usar_maiusculas=usar_maiusculas,
            usar_minusculas=usar_minusculas,
            usar_numeros=usar_numeros,
            usar_especiais=usar_especiais
        )
        for _ in range(quantidade)
    ]


def criar_parser():
    """
    Cria o parser de argumentos da linha de comando.
    """

    parser = argparse.ArgumentParser(
        description="SecurePass CLI - Gerador de senhas seguras."
    )

    parser.add_argument(
        "-t",
        "--tamanho",
        type=int,
        default=16,
        help="Tamanho da senha. Valor padrão: 16."
    )

    parser.add_argument(
        "-q",
        "--quantidade",
        type=int,
        default=1,
        help="Quantidade de senhas a gerar. Valor padrão: 1."
    )

    parser.add_argument(
        "--sem-maiusculas",
        action="store_true",
        help="Remove letras maiúsculas da senha."
    )

    parser.add_argument(
        "--sem-minusculas",
        action="store_true",
        help="Remove letras minúsculas da senha."
    )

    parser.add_argument(
        "--sem-numeros",
        action="store_true",
        help="Remove números da senha."
    )

    parser.add_argument(
        "--sem-especiais",
        action="store_true",
        help="Remove caracteres especiais da senha."
    )

    return parser


def main():
    parser = criar_parser()
    args = parser.parse_args()

    try:
        senhas = gerar_multiplas_senhas(
            quantidade=args.quantidade,
            tamanho=args.tamanho,
            usar_maiusculas=not args.sem_maiusculas,
            usar_minusculas=not args.sem_minusculas,
            usar_numeros=not args.sem_numeros,
            usar_especiais=not args.sem_especiais
        )

        print("\nSenhas geradas:\n")

        for indice, senha in enumerate(senhas, start=1):
            print(f"{indice}. {senha}")

        print()

    except ValueError as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    main()