from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# ---------------------------
# 1. Add Sheep Test
# ---------------------------
def test_add_sheep():   # Leo Cardenas
    response = client.get("/sheep/")
    assert response.status_code == 200

    all_sheep = response.json()
    assert isinstance(all_sheep, list)
    assert len(all_sheep) >= 6  # initial DB has 6 sheep

    sheep_info = {
        "id": 7,
        "name": "Shawn",
        "breed": "Babydoll",
        "sex": "ewe"
    }

    response = client.post("/sheep/", json=sheep_info)
    assert response.status_code == 201
    assert response.json() == sheep_info

    get_response = client.get("/sheep/7")
    assert get_response.status_code == 200
    assert get_response.json() == sheep_info


# ---------------------------
# 2. Update Sheep Test
# ---------------------------
def test_update_sheep_data():
    updated_sheep = {
        "id": 1,
        "name": "Spice-Updated",
        "breed": "Gotland",
        "sex": "ewe"
    }

    response = client.put("/sheep/1", json=updated_sheep)
    assert response.status_code == 200
    assert response.json() == updated_sheep

    get_response = client.get("/sheep/1")
    assert get_response.json() == updated_sheep


# ---------------------------
# 3. Delete Sheep Test
# ---------------------------
def test_delete_sheep():
    assert client.get("/sheep/1").status_code == 200

    response = client.delete("/sheep/1")
    assert response.status_code == 204

    get_response = client.get("/sheep/1")
    assert get_response.json() is None
