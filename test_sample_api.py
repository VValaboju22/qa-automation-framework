import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user_returns_200_and_required_fields():
    response = requests.get(f"{BASE_URL}/users/2", timeout=10)
    assert response.status_code == 200
    user = response.json()
    assert user["id"] == 2
    assert user["name"]
    assert "@" in user["email"]
    assert user["address"]["city"]


def test_get_post_returns_200_and_required_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert post["userId"] == 1
    assert post["title"]
    assert post["body"]


def test_get_missing_user_returns_404():
    response = requests.get(f"{BASE_URL}/users/99999", timeout=10)
    assert response.status_code == 404
