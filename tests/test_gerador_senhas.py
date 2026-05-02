import pytest
import string

from gerador_sdirenhas import gerar_senha, gerar_multiplas_senhas


CARACTERES_ESPECIAIS = "!@#$%&*()-_=+[]{};:,.<>?/"


def test_gerar_senha_com_tamanho_padrao():
    senha = gerar_senha()
    assert len(senha) == 16


def test_gerar_senha_com_tamanho_personalizado():
    senha = gerar_senha(tamanho=24)
    assert len(senha) == 24


def test_gerar_senha_contem_maiuscula_minuscula_numero_e_especial():
    senha = gerar_senha(tamanho=20)

    assert any(c in string.ascii_uppercase for c in senha)
    assert any(c in string.ascii_lowercase for c in senha)
    assert any(c in string.digits for c in senha)
    assert any(c in CARACTERES_ESPECIAIS for c in senha)


def test_gerar_senha_sem_caracteres_especiais():
    senha = gerar_senha(tamanho=20, usar_especiais=False)

    assert not any(c in CARACTERES_ESPECIAIS for c in senha)
    assert any(c in string.ascii_uppercase for c in senha)
    assert any(c in string.ascii_lowercase for c in senha)
    assert any(c in string.digits for c in senha)


def test_gerar_senha_apenas_numeros():
    senha = gerar_senha(
        tamanho=10,
        usar_maiusculas=False,
        usar_minusculas=False,
        usar_numeros=True,
        usar_especiais=False
    )

    assert len(senha) == 10
    assert all(c in string.digits for c in senha)


def test_erro_quando_nenhum_tipo_de_caractere_foi_selecionado():
    with pytest.raises(ValueError):
        gerar_senha(
            tamanho=10,
            usar_maiusculas=False,
            usar_minusculas=False,
            usar_numeros=False,
            usar_especiais=False
        )


def test_erro_quando_tamanho_menor_que_quantidade_de_conjuntos():
    with pytest.raises(ValueError):
        gerar_senha(
            tamanho=2,
            usar_maiusculas=True,
            usar_minusculas=True,
            usar_numeros=True,
            usar_especiais=True
        )


def test_gerar_multiplas_senhas():
    senhas = gerar_multiplas_senhas(quantidade=5, tamanho=12)

    assert len(senhas) == 5
    assert all(len(senha) == 12 for senha in senhas)


def test_erro_quantidade_menor_que_um():
    with pytest.raises(ValueError):
        gerar_multiplas_senhas(quantidade=0)