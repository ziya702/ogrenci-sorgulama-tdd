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
