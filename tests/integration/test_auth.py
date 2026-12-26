
def test_login_success(client):
    response = client.post(
        "/auth/login",
        json={
            "username": "admin",
            "password": "Admin@12345"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_invalid_password(client):
    response = client.post(
        "/auth/login",
        json={
            "username": "admin",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"
