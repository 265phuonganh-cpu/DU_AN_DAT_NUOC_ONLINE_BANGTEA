
def test_menu_search_vietnamese_upper_case(client):
    r = client.get('/menu', params={'q': 'ĐÀO'})
    assert 'Trà đào cam sả' in r.text
    assert 'Cà phê sữa đá' not in r.text


def test_menu_search_unaccented(client):
    r = client.get('/menu', params={'q': 'tra sua'})
    assert 'Hồng trà sữa' in r.text
    assert 'Cà phê sữa đá' not in r.text


def test_menu_filter_by_category(client):
    r = client.get('/menu', params={'category_id': '3'})
    assert 'Bạc xỉu' in r.text
    assert 'Hồng trà sữa' not in r.text


def test_menu_empty_result(client):
    assert 'Không tìm thấy' in client.get(
        '/menu', params={'q': 'zzzz'}
    ).text
