from flask import Blueprint, current_app, redirect, render_template, request, session, url_for

from app.models import Cliente, salvar_cliente
from app.services.validation import (
    validar_cpf,
    validar_data_nascimento,
    validar_email,
    validar_nome,
    validar_telefone,
)


public_bp = Blueprint("public", __name__)

CAMPO_CONFIG = [
    ("nome", "Nome completo", "text", "Informe seu nome completo.", validar_nome),
    ("cpf", "CPF", "text", "Digite seu CPF.", validar_cpf),
    ("data_nascimento", "Data de nascimento", "text", "Use o formato DD/MM/AAAA.", validar_data_nascimento),
    ("telefone", "Telefone", "tel", "Digite seu telefone com DDD.", validar_telefone),
    ("email", "E-mail", "email", "Digite seu endereço de e-mail.", validar_email),
]


def _limpar_cadastro() -> None:
    for nome, *_ in CAMPO_CONFIG:
        session.pop(f"cadastro_{nome}", None)
    session.pop("cadastro_indice", None)


@public_bp.get("/")
def inicio():
    return render_template("public/inicio.html")


@public_bp.get("/cadastro/voz")
def cadastro_por_voz():
    campos = [{"nome": nome, "rotulo": rotulo, "ajuda": ajuda} for nome, rotulo, _tipo, ajuda, _validar in CAMPO_CONFIG]
    return render_template("public/cadastro_voz.html", campos=campos)


@public_bp.post("/cadastro/voz/finalizar")
def finalizar_cadastro_por_voz():
    dados = {nome: request.form.get(nome, "").strip() for nome, *_ in CAMPO_CONFIG}
    for nome, rotulo, _tipo, _ajuda, validar in CAMPO_CONFIG:
        if not validar(dados[nome]):
            campos = [{"nome": campo_nome, "rotulo": campo_rotulo, "ajuda": campo_ajuda} for campo_nome, campo_rotulo, _campo_tipo, campo_ajuda, _validar in CAMPO_CONFIG]
            erro = "CPF inválido. Informe 11 dígitos e confira os dígitos verificadores." if nome == "cpf" else f"Confira o campo {rotulo.lower()}."
            return render_template("public/cadastro_voz.html", campos=campos, dados=dados, erro=erro), 200
    for nome, valor in dados.items():
        session[f"cadastro_{nome}"] = valor
    session["cadastro_indice"] = len(CAMPO_CONFIG)
    return redirect(url_for("public.cadastro_revisao"))


@public_bp.route("/cadastro/digitando", methods=["GET", "POST"])
def cadastro_digitando():
    indice = int(session.get("cadastro_indice", 0))
    if request.method == "POST":
        if request.form.get("acao") == "cancelar":
            _limpar_cadastro()
            return redirect(url_for("public.inicio"))
        if request.form.get("acao") == "voltar":
            indice = max(0, indice - 1)
            session["cadastro_indice"] = indice
            return redirect(url_for("public.cadastro_digitando"))
        nome, rotulo, tipo, ajuda, validar = CAMPO_CONFIG[indice]
        valor = request.form.get(nome, "").strip()
        if not validar(valor):
            erro = "CPF inválido. Informe 11 dígitos e confira os dígitos verificadores." if nome == "cpf" else f"Confira o campo {rotulo.lower()}."
            return render_template("public/cadastro_digitando.html", campo=(nome, rotulo, tipo, ajuda), valor=valor, erro=erro, indice=indice, total=len(CAMPO_CONFIG))
        session[f"cadastro_{nome}"] = valor
        indice += 1
        session["cadastro_indice"] = indice
        if indice == len(CAMPO_CONFIG):
            return redirect(url_for("public.cadastro_revisao"))
        return redirect(url_for("public.cadastro_digitando"))

    nome, rotulo, tipo, ajuda, _ = CAMPO_CONFIG[indice]
    return render_template("public/cadastro_digitando.html", campo=(nome, rotulo, tipo, ajuda), valor=session.get(f"cadastro_{nome}", ""), indice=indice, total=len(CAMPO_CONFIG))


@public_bp.get("/cadastro/revisao")
def cadastro_revisao():
    if any(f"cadastro_{nome}" not in session for nome, *_ in CAMPO_CONFIG):
        return redirect(url_for("public.cadastro_digitando"))
    dados = {nome: session[f"cadastro_{nome}"] for nome, *_ in CAMPO_CONFIG}
    return render_template("public/cadastro_revisao.html", dados=dados)


@public_bp.post("/cadastro/confirmar")
def confirmar_cadastro():
    if any(f"cadastro_{nome}" not in session for nome, *_ in CAMPO_CONFIG):
        return redirect(url_for("public.cadastro_digitando"))
    dados = {nome: session[f"cadastro_{nome}"] for nome, *_ in CAMPO_CONFIG}
    cliente = Cliente(**dados)
    salvar_cliente(cliente, current_app.config["DATABASE"])
    _limpar_cadastro()
    return render_template("public/cadastro_sucesso.html")


@public_bp.post("/cadastro/cancelar")
def cancelar_cadastro():
    _limpar_cadastro()
    return redirect(url_for("public.inicio"))
