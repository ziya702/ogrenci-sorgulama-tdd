def test_extra_spaces_page(client):
    html = client.get("/", {"student_no": " 20260001 "}).content.decode("utf-8")
    assert "Ada Deniz" in html
