import pytest
from app import create_app
from app.extensions import db as _db


@pytest.fixture(scope='function')
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False

    with app.app_context():
        _db.create_all()
        yield app
        _db.session.remove()
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def authenticated_client(client, app):
    """Logged-in test client."""
    from app.models import User  # Import inside fixture

    with app.app_context():
        user = User(username='testuser')
        user.set_password('testpass')

        _db.session.add(user)
        _db.session.commit()

    client.post('/login', json={
        'username': 'testuser',
        'password': 'testpass'
    })

    return client


@pytest.fixture
def sample_joke(app):
    from app.models import User, Joke  # Import inside fixture

    with app.app_context():
        user = User(username='jokemaker')
        user.set_password('testpass')
        _db.session.add(user)
        _db.session.commit()

        joke = Joke(
            text="Why did the chicken cross the road?",
            submitted_by=user.id
        )
        _db.session.add(joke)
        _db.session.commit()

        return joke.id