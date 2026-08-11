from functools import wraps

from flask import Blueprint, current_app, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from app.models import Cliente, atualizar_cliente, excluir_cliente, listar_clientes, obter_cliente
from app.services.validation import validar_cpf, validar_data_nascimento, validar_email, validar_nome, validar_telefone


admin_bp = Blueprint("admin", __name__)


def administrador_necessario(func):
    @wraps(func)
    def protegido(*args, **kwargs):
        if not session.get("administrador_autenticado"):
            return redirect(url_for("admin.login"))
        return func(*args, **kwargs)
    return protegido


def _validar_dados(formulario: dict) -> tuple[Cliente | None, str | None]:
    dados = {campo: formulario.get(campo, "").strip() for campo in ("nome", "cpf", "data_nascimento", "telefone", "email")}
    regras = (
        ("nome", validar_nome, "nome completo"),
        ("cpf", validar_cpf, "CPF"),
        ("data_nascimento", validar_data_nascimento, "data de nascimento"),
        ("telefone", validar_telefone, "telefone"),
        ("email", validar_email, "e-mail"),
    )
    for campo, validar, rotulo in regras:
        if not validar(dados[campo]):
            return None, f"Confira o campo {rotulo}."
    return Cliente(**dados), None


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    erro = None
    if request.method == "POST":
        senha = request.form.get("senha", "")
        if check_password_hash(current_app.config["ADMIN_PASSWORD_HASH"], senha):
            session.clear()
            session.permanent = True
            session["administrador_autenticado"] = True
            return redirect(url_for("admin.dashboard"))
        erro = "Senha incorreta."
    return render_template("admin/login.html", erro=erro)


@admin_bp.route("/", methods=["GET"], strict_slashes=False)
@administrador_necessario
def dashboard():
    busca = request.args.get("q", "")
    clientes = listar_clientes(current_app.config["DATABASE"], busca)
    return render_template("admin/dashboard.html", clientes=clientes, busca=busca)


@admin_bp.route("/clientes/<int:cliente_id>/editar", methods=["GET", "POST"])
@administrador_necessario
def editar_cliente(cliente_id: int):
    cliente_atual = obter_cliente(cliente_id, current_app.config["DATABASE"])
    if not cliente_atual:
        return redirect(url_for("admin.dashboard"))
    erro = None
    dados = cliente_atual
    if request.method == "POST":
        cliente, erro = _validar_dados(request.form)
        dados = request.form
        if cliente:
            atualizar_cliente(cliente_id, cliente, current_app.config["DATABASE"])
            return redirect(url_for("admin.dashboard"))
    return render_template("admin/editar.html", cliente=dados, erro=erro)


@admin_bp.route("/clientes/<int:cliente_id>/excluir", methods=["GET", "POST"])
@administrador_necessario
def confirmar_exclusao(cliente_id: int):
    cliente = obter_cliente(cliente_id, current_app.config["DATABASE"])
    if not cliente:
        return redirect(url_for("admin.dashboard"))
    if request.method == "POST":
        excluir_cliente(cliente_id, current_app.config["DATABASE"])
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/excluir.html", cliente=cliente)


@admin_bp.post("/logout")
@administrador_necessario
def logout():
    session.clear()
    return redirect(url_for("admin.login"))
