from app import create_app


def test_tela_inicial_esta_disponivel():
    app = create_app()
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Bem-vindo" in response.data
    assert b"theme-toggle" in response.data
    assert b"Modo escuro" in response.data


def test_login_administrativo_esta_disponivel():
    app = create_app()
    client = app.test_client()

    response = client.get("/admin/login")

    assert response.status_code == 200
    assert b"rea administrativa" in response.data
    assert b"theme-toggle" in response.data
