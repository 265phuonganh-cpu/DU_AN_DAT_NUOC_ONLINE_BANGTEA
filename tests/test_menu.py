def test_home_page(client):
    assert client.get('/').status_code == 200


def test_menu_lists_drinks(client):
    r = client.get('/menu')
    assert r.status_code == 200
    assert 'Trà sữa trân châu đường đen' in r.text


def test_drink_detail_page(client):
    r = client.get('/menu/1')
    assert r.status_code == 200
    assert 'Trà sữa trân châu đường đen' in r.text


def test_drink_detail_not_found(client):
    r = client.get('/menu/9999')
    assert r.status_code == 404
