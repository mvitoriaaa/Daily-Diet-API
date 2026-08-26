import requests

# Testes CRUD para a Daily Diet API

BASE_URL = "http://localhost:5000"  # Base URL da API Flask
meals = []  # guarda os IDs criados para reutilizar entre os testes


# criar refeição
def test_create_meal():
    new_meal_data = {
        "name": "Almoço",
        "description": "Arroz, feijão e frango",
        "date_time": "2026-08-26T12:30:00",
        "is_on_diet": True,
    }

    response = requests.post(f"{BASE_URL}/meals", json=new_meal_data)
    assert response.status_code == 201
    response_json = response.json()
    assert "message" in response_json
    assert "id" in response_json
    meals.append(response_json["id"])  # armazena o ID para os testes seguintes


# criar sem 'name' deve falhar com 400
def test_create_meal_sem_nome():
    response = requests.post(f"{BASE_URL}/meals", json={"description": "sem nome"})
    assert response.status_code == 400


# listar todas as refeições
def test_get_meals():
    response = requests.get(f"{BASE_URL}/meals")
    assert response.status_code == 200
    response_json = response.json()
    assert "meals" in response_json
    assert "total_meals" in response_json


# buscar uma refeição específica
def test_get_meal():
    if meals:
        meal_id = meals[0]
        response = requests.get(f"{BASE_URL}/meals/{meal_id}")
        assert response.status_code == 200
        response_json = response.json()
        assert meal_id == response_json["id"]


# atualizar refeição (todos os campos)
def test_update_meal():
    if meals:
        meal_id = meals[0]
        payload = {
            "name": "Almoço atualizado",
            "description": "Nova descrição",
            "date_time": "2026-08-26T13:00:00",
            "is_on_diet": False,
        }
        response = requests.put(f"{BASE_URL}/meals/{meal_id}", json=payload)
        assert response.status_code == 200
        response_json = response.json()
        assert "message" in response_json

        # confirma que os dados foram atualizados
        response = requests.get(f"{BASE_URL}/meals/{meal_id}")
        assert response.status_code == 200
        response_json = response.json()
        assert response_json["name"] == payload["name"]
        assert response_json["description"] == payload["description"]
        assert response_json["is_on_diet"] == payload["is_on_diet"]


# apagar a refeição
def test_delete_meal():
    if meals:
        meal_id = meals[0]
        response = requests.delete(f"{BASE_URL}/meals/{meal_id}")
        assert response.status_code == 200

        # depois de apagar, buscar deve retornar 404
        response = requests.get(f"{BASE_URL}/meals/{meal_id}")
        assert response.status_code == 404
