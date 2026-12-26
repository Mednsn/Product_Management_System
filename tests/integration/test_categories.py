
def get_auth_headers(client):
    response = client.post(
        "/auth/login",
        json={
            "username": "admin",
            "password": "Admin@12345"
        }
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_create_category_success(client):
    headers = get_auth_headers(client)

    response = client.post(
        "/categories/",
        json={"name": "Electronics"},
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Electronics"
    assert "id" in response.json()


def test_get_all_categories(client):
    headers = get_auth_headers(client)

    client.post(
        "/categories/",
        json={"name": "Electronics"},
        headers=headers
    )

    response = client.get(
        "/categories/",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Electronics"


def test_categories_without_token(client):
    response = client.get("/categories/")

    assert response.status_code == 401
