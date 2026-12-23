import pytest

from src.app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    return app.test_client()


def make_category(client, name="Gıda"):
    return client.post("/categories", json={"name": name}).get_json()["id"]


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_add_and_list_category(client):
    make_category(client, "Gıda")
    res = client.get("/categories")
    assert [c["name"] for c in res.get_json()] == ["Gıda"]


def test_duplicate_category_rejected(client):
    make_category(client, "Gıda")
    res = client.post("/categories", json={"name": "Gıda"})
    assert res.status_code == 409


def test_add_donation(client):
    cid = make_category(client)
    res = client.post(
        "/donations", json={"donor_name": "Ayşe", "amount": 500, "category_id": cid}
    )
    assert res.status_code == 201
    assert len(client.get("/donations").get_json()) == 1


def test_donation_validation(client):
    cid = make_category(client)
    bad_amount = client.post(
        "/donations", json={"donor_name": "Ali", "amount": -5, "category_id": cid}
    )
    bad_category = client.post(
        "/donations", json={"donor_name": "Ali", "amount": 5, "category_id": 999}
    )
    assert bad_amount.status_code == 400
    assert bad_category.status_code == 404


def test_add_distribution(client):
    cid = make_category(client)
    res = client.post(
        "/distributions", json={"beneficiary": "Aile A", "amount": 100, "category_id": cid}
    )
    assert res.status_code == 201
    assert len(client.get("/distributions").get_json()) == 1


def test_summary_balance(client):
    cid = make_category(client)
    client.post("/donations", json={"donor_name": "A", "amount": 1000, "category_id": cid})
    client.post("/distributions", json={"beneficiary": "B", "amount": 400, "category_id": cid})
    data = client.get("/summary").get_json()
    assert data["total_donated"] == 1000
    assert data["total_distributed"] == 400
    assert data["total_balance"] == 600


def test_ui_page_served(client):
    res = client.get("/ui")
    assert res.status_code == 200
    assert res.mimetype == "text/html"
    assert "Bağış ve Yardım Takip Sistemi" in res.get_data(as_text=True)


def test_root_points_to_ui(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["ui"] == "/ui"
