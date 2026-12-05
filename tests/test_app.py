from app import create_app


def test_home_page_handles_unavailable_database():
    app = create_app({'TESTING': True})
    response = app.test_client().get('/')
    assert response.status_code == 200
    assert b'No vehicle records to display yet' in response.data or b'Database is not ready' in response.data
