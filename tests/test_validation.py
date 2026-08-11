from app.services.validation import (
    validar_cpf,
    validar_data_nascimento,
    validar_email,
    validar_nome,
    validar_telefone,
)


def test_validar_nome_rejeita_valor_vazio():
    assert validar_nome("") is False


def test_validar_nome_aceita_valor_preenchido():
    assert validar_nome("Ana Silva") is True


def test_validar_nome_exige_dois_termos():
    assert validar_nome("Ana") is False


def test_validar_cpf_aceita_cpf_com_digitos_verificadores_validos():
    assert validar_cpf("529.982.247-25") is True


def test_validar_cpf_rejeita_digitos_invalidos():
    assert validar_cpf("529.982.247-26") is False


def test_validar_data_nascimento_rejeita_data_futura_e_formato_invalido():
    assert validar_data_nascimento("31/02/2000") is False
    assert validar_data_nascimento("31/12/2999") is False


def test_validar_telefone_exige_dez_ou_onze_digitos():
    assert validar_telefone("(11) 99999-8888") is True
    assert validar_telefone("9999-8888") is False


def test_validar_email_exige_formato_de_email():
    assert validar_email("cliente@empresa.com") is True
    assert validar_email("cliente-empresa.com") is False
