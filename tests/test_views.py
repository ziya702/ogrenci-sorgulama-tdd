def test_s1_page_heading(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")
