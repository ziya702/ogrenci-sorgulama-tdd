def test_s1_page_heading(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_initial_form_and_message(client):
    html = client.get("/").content.decode("utf-8")
    for element_id in ("search-form", "student-number", "search-button"):
        assert f'id="{element_id}"' in html
    assert "Öğrenci numarası giriniz." in html
    assert 'id="result-card"' not in html


def test_s2_shows_ada(client):
    html = client.get("/", {"student_no": "20260001"}).content.decode("utf-8")
    assert 'id="result-card"' in html
    assert "Ada Deniz" in html and "20260001" in html


def test_s3_shows_ege(client):
    html = client.get("/", {"student_no": "20260002"}).content.decode("utf-8")
    assert "Ege Kaya" in html and "Ada Deniz" not in html


def test_s4_unknown_number_page(client):
    html = client.get("/", {"student_no": "99999999"}).content.decode("utf-8")
    assert 'id="result-card"' not in html
    assert "Öğrenci bulunamadı." in html


def test_s6_empty_query_page(client):
    response = client.get("/", {"student_no": ""})
    assert response.status_code == 200
    html = response.content.decode("utf-8")
    for element_id in ("search-form", "student-number", "search-button"):
        assert f'id="{element_id}"' in html
    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="result-card"' not in html
