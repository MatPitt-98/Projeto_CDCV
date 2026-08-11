"""Validações dos dados coletados no cadastro."""

from datetime import date, datetime
import re


def _somente_digitos(valor: str) -> str:
    return re.sub(r"\D", "", valor or "")


def validar_nome(nome: str) -> bool:
    termos = (nome or "").strip().split()
    return len(termos) >= 2 and all(any(letra.isalpha() for letra in termo) for termo in termos)


def validar_cpf(cpf: str) -> bool:
    digitos = _somente_digitos(cpf)
    if len(digitos) != 11 or len(set(digitos)) == 1:
        return False
    for tamanho in (9, 10):
        soma = sum(int(digitos[indice]) * (tamanho + 1 - indice) for indice in range(tamanho))
        resto = (soma * 10) % 11
        esperado = 0 if resto == 10 else resto
        if int(digitos[tamanho]) != esperado:
            return False
    return True


def validar_data_nascimento(data_texto: str) -> bool:
    try:
        nascimento = datetime.strptime(data_texto or "", "%d/%m/%Y").date()
    except ValueError:
        return False
    return nascimento <= date.today()


def validar_telefone(telefone: str) -> bool:
    return len(_somente_digitos(telefone)) in (10, 11)


def validar_email(email: str) -> bool:
    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email or ""))
