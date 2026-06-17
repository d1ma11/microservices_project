import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_create_order_no_token(client):
    response = client.post('/create_order', json={'item': 'book'})
    assert response.status_code == 403
    assert response.json['message'] == 'Unauthorized'

def test_create_order_with_valid_token(client, mocker):
    # Мокаем запрос к Auth API
    mock_post = mocker.patch('requests.post')
    mock_post.return_value.status_code = 200
    mock_post.return_value.json.return_value = {'valid': True}

    response = client.post(
        '/create_order',
        headers={'Authorization': 'fake-jwt-token'},
        json={'item': 'laptop'}
    )
    assert response.status_code == 201
    assert 'order_id' in response.json
