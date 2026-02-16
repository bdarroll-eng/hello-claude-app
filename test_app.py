from app import app


def test_index_returns_html():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Hello App" in response.data


def test_api_greet_default():
    client = app.test_client()
    response = client.get("/api/greet")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, World!"}


def test_api_greet_with_name():
    client = app.test_client()
    response = client.get("/api/greet?name=Claude")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, Claude!"}


def test_api_shout():
    client = app.test_client()
    response = client.get("/api/shout?name=Claude")
    assert response.status_code == 200
    assert response.get_json() == {"message": "HELLO, CLAUDE!"}


def test_api_reverse():
    client = app.test_client()
    response = client.get("/api/reverse?name=Claude")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, edualC!"}
