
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


def test_create_product_success(client):
    headers = get_auth_headers(client)

    category_response = client.post(
        "/categories/",
        json={"name": "Electronics"},
        headers=headers
    )

    category_id = category_response.json()["id"]

    response = client.post(
        "/products/",
        json={
            "name": "Laptop",
            "price": 1200,
            "category_id": category_id
        },
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Laptop"
    assert response.json()["price"] == "1200.00"
    assert response.json()["category_id"] == category_id


def test_create_product_category_not_found(client):
    headers = get_auth_headers(client)

    response = client.post(
        "/products/",
        json={
            "name": "Laptop",
            "price": 1200,
            "category_id": 999
        },
        headers=headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found"


def test_products_without_token(client):
    response = client.get("/products/")

    assert response.status_code == 401
