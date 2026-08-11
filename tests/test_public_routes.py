import unittest
import tempfile
from pathlib import Path
import sqlite3

from app import create_app
from app.models import inicializar_banco


class PublicRoutesTestCase(unittest.TestCase):
    def setUp(self) -> None:
        app = create_app()
        app.config.update(TESTING=True)
        self.temp_dir = tempfile.TemporaryDirectory()
        app.config["DATABASE"] = str(Path(self.temp_dir.name) / "test.sqlite3")
        inicializar_banco(app.config["DATABASE"])
        self.client = app.test_client()

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_inicio_aponta_para_os_dois_metodos_de_cadastro(self) -> None:
        response = self.client.get("/")

        self.assertIn(b'href="/cadastro/voz"', response.data)
        self.assertIn(b'href="/cadastro/digitando"', response.data)
        self.assertIn("Área administrativa".encode("utf-8"), response.data)

    def test_layout_compartilhado_exibe_controle_de_tema(self) -> None:
        publico = self.client.get("/")
        admin = self.client.get("/admin/login")

        self.assertIn(b'id="theme-toggle"', publico.data)
        self.assertIn(b'Modo escuro', publico.data)
        self.assertIn(b'id="theme-toggle"', admin.data)
        self.assertIn(b'caps-lock-warning', publico.data)

    def test_cadastro_por_voz_exibe_tela_de_coleta(self) -> None:
        response = self.client.get("/cadastro/voz")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Cadastro por voz", response.data)

    def test_cadastro_por_voz_exibe_controles_de_reconhecimento(self) -> None:
        response = self.client.get("/cadastro/voz")

        self.assertIn(b"speech-start", response.data)
        self.assertIn(b"speech-transcript", response.data)
        self.assertIn(b"pt-BR", response.data)

    def test_cadastro_por_voz_envia_valores_confirmados_para_revisao(self) -> None:
        response = self.client.post("/cadastro/voz/finalizar", data={
            "nome": "Ana Silva", "cpf": "52998224725", "data_nascimento": "10/05/1990",
            "telefone": "11999998888", "email": "ana@example.com",
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, "/cadastro/revisao")

    def test_cadastro_por_voz_conclui_apos_revisao_e_confirmacao(self) -> None:
        self.client.post("/cadastro/voz/finalizar", data={
            "nome": "Ana Silva", "cpf": "52998224725", "data_nascimento": "10/05/1990",
            "telefone": "11999998888", "email": "ana@example.com",
        })
        revisao = self.client.get("/cadastro/revisao")
        final = self.client.post("/cadastro/confirmar")

        self.assertEqual(revisao.status_code, 200)
        self.assertEqual(final.status_code, 200)
        self.assertIn(b"Cadastro realizado", final.data)

    def test_cadastro_por_voz_rejeita_valor_invalido_no_servidor(self) -> None:
        response = self.client.post("/cadastro/voz/finalizar", data={
            "nome": "Ana Silva", "cpf": "12345678913", "data_nascimento": "10/05/1990",
            "telefone": "11999998888", "email": "ana@example.com",
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"CPF", response.data)

    def test_cadastro_digitando_exibe_tela_de_coleta(self) -> None:
        response = self.client.get("/cadastro/digitando")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Cadastro digitando", response.data)

    def test_campo_de_data_tem_mascara_automatica(self) -> None:
        self.client.post("/cadastro/digitando", data={"nome": "Ana Silva"})
        self.client.post("/cadastro/digitando", data={"cpf": "52998224725"})
        response = self.client.get("/cadastro/digitando")

        self.assertIn(b'data-mask="data"', response.data)
        self.assertIn(b'placeholder="DD/MM/AAAA"', response.data)
        self.assertIn(b'inputmode="numeric"', response.data)

    def test_cadastro_avanca_pelos_campos_e_exibe_revisao(self) -> None:
        dados = [
            ("nome", "Ana Silva"),
            ("cpf", "52998224725"),
            ("data_nascimento", "10/05/1990"),
            ("telefone", "11999998888"),
            ("email", "ana@example.com"),
        ]
        for campo, valor in dados:
            response = self.client.post("/cadastro/digitando", data={campo: valor})
            self.assertEqual(response.status_code, 302)
        response = self.client.get("/cadastro/revisao")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Revise seu cadastro", response.data)
        self.assertIn(b"ana@example.com", response.data)

    def test_cadastro_rejeita_cpf_invalido_sem_avancar(self) -> None:
        self.client.post("/cadastro/digitando", data={"nome": "Ana Silva"})
        response = self.client.post("/cadastro/digitando", data={"cpf": "11111111111"})

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"CPF inv\xc3\xa1lido", response.data)
        self.assertIn(b"11111111111", response.data)
        self.assertEqual(self.client.get("/cadastro/digitando").status_code, 200)

    def test_confirmacao_salva_cliente_e_limpa_sessao(self) -> None:
        dados = [("nome", "Ana Silva"), ("cpf", "52998224725"), ("data_nascimento", "10/05/1990"), ("telefone", "11999998888"), ("email", "ana@example.com")]
        for campo, valor in dados:
            self.client.post("/cadastro/digitando", data={campo: valor})

        response = self.client.post("/cadastro/confirmar")
        self.assertIn(b"Cadastro realizado com sucesso", response.data)
        banco = sqlite3.connect(self.client.application.config["DATABASE"])
        try:
            self.assertEqual(banco.execute("SELECT COUNT(*) FROM clientes").fetchone()[0], 1)
        finally:
            banco.close()
        self.assertEqual(self.client.get("/cadastro/revisao").status_code, 302)

    def test_cancelamento_limpa_sessao_sem_salvar(self) -> None:
        self.client.post("/cadastro/digitando", data={"nome": "Ana Silva"})
        response = self.client.post("/cadastro/cancelar")

        self.assertEqual(response.status_code, 302)
        banco = sqlite3.connect(self.client.application.config["DATABASE"])
        try:
            self.assertEqual(banco.execute("SELECT COUNT(*) FROM clientes").fetchone()[0], 0)
        finally:
            banco.close()
