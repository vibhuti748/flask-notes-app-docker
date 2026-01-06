import pytest
from website import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    with app.test_client() as client:
        yield client

def test_home_requires_login(client):
    response = client.get('/')
    # Should redirect to login if not logged in
    assert response.status_code == 302
    assert '/login' in response.headers['Location']
