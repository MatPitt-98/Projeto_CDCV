import sqlite3
import tempfile
import unittest
from pathlib import Path

from app import create_app
from app.models import Cliente, inicializar_banco, salvar_cliente


class AdminRoutesTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.app = create_app()
        self.app.config.update(TESTING=True, DATABASE=str(Path(self.temp_dir.name) / "admin.sqlite3"))
        inicializar_banco(self.app.config["DATABASE"])
        self.client = self.app.test_client()
        salvar_cliente(Cliente("Ana Silva", "52998224725", "10/05/1990", "11999998888", "ana@example.com"), self.app.config["DATABASE"])

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def _login(self) -> None:
        response = self.client.post("/admin/login", data={"senha": "admin123"})
        self.assertEqual(response.status_code, 302)

    def test_senha_incorreta_nao_libera_area_administrativa(self) -> None:
        response = self.client.post("/admin/login", data={"senha": "errada"})

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Senha incorreta", response.data)
        self.assertEqual(self.client.get("/admin").status_code, 302)

    def test_senha_correta_exibe_clientes(self) -> None:
        self._login()
        response = self.client.get("/admin")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Ana Silva", response.data)
        self.assertIn(b"Editar", response.data)
        self.assertIn(b"Excluir", response.data)

    def test_tabela_administrativa_usa_scroll_vertical(self) -> None:
        with self.client.get("/static/css/app.css") as css:
            self.assertIn(b"overflow-x: hidden", css.data)
            self.assertIn(b"overflow-y: auto", css.data)
            self.assertIn(b"table-layout: fixed", css.data)
            self.assertIn(b"white-space: nowrap", css.data)
            self.assertIn(b"box-shadow: 0 3px 0", css.data)
            self.assertIn(b"border: 2px solid color-mix", css.data)

    def test_temas_usam_papeis_de_parede_complementares(self) -> None:
        with self.client.get("/static/css/app.css") as css:
            self.assertIn(b"wallpaper-light.png", css.data)
            self.assertIn(b"wallpaper-dark.png", css.data)

    def test_acoes_da_tabela_nao_quebram_palavras(self) -> None:
        with self.client.get("/static/css/app.css") as css:
            self.assertIn(b".acoes .botao", css.data)
            self.assertIn(b"white-space: nowrap", css.data)

    def test_pesquisa_filtra_clientes_por_nome(self) -> None:
        self._login()
        response = self.client.get("/admin?q=Ana")

        self.assertIn(b"Ana Silva", response.data)
        self.assertNotIn(b"Nenhum cliente encontrado", response.data)

    def test_edicao_valida_atualiza_cliente(self) -> None:
        self._login()
        response = self.client.post("/admin/clientes/1/editar", data={
            "nome": "Ana Souza", "cpf": "52998224725", "data_nascimento": "10/05/1990",
            "telefone": "11999998888", "email": "ana.souza@example.com",
        })

        self.assertEqual(response.status_code, 302)
        self.assertIn(b"Ana Souza", self.client.get("/admin").data)

    def test_exclusao_exige_confirmacao_e_remove_cliente(self) -> None:
        self._login()
        confirmacao = self.client.get("/admin/clientes/1/excluir")
        self.assertEqual(confirmacao.status_code, 200)
        self.assertIn(b"Deseja realmente excluir", confirmacao.data)

        response = self.client.post("/admin/clientes/1/excluir")
        self.assertEqual(response.status_code, 302)
        banco = sqlite3.connect(self.app.config["DATABASE"])
        try:
            self.assertEqual(banco.execute("SELECT COUNT(*) FROM clientes").fetchone()[0], 0)
        finally:
            banco.close()

    def test_logout_bloqueia_area_administrativa(self) -> None:
        self._login()
        self.client.post("/admin/logout")

        self.assertEqual(self.client.get("/admin").status_code, 302)
