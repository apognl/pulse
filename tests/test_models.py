import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from app.core.database import Base
from app.models import User, Competitor, Signal, Action, Feedback
from app.models.user import SubscriptionTier
from app.models.action import Priority, Status


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()
    Base.metadata.drop_all(engine)


# --- helpers ---

def make_user(email="test@example.com", password="hashed"):
    return User(email=email, hashed_password=password)

def make_competitor(user_id, name="Acme"):
    return Competitor(user_id=user_id, name=name)

def make_signal(competitor_id, url="https://example.com/news/1"):
    return Signal(competitor_id=competitor_id, title="Test Signal", url=url)

def make_action(signal_id):
    return Action(signal_id=signal_id, body="Do something about this.")

def make_feedback(user_id, action_id, rating="up"):
    return Feedback(user_id=user_id, action_id=action_id, rating=rating)


# --- tests ---

def test_create_user(db):
    user = make_user()
    db.add(user)
    db.commit()

    result = db.query(User).filter_by(email="test@example.com").one()
    assert result.email == "test@example.com"
    assert result.subscription_tier == SubscriptionTier.free
    assert result.is_active is True


def test_user_email_unique(db):
    db.add(make_user(email="dup@example.com"))
    db.commit()

    db.add(make_user(email="dup@example.com"))
    with pytest.raises(IntegrityError):
        db.commit()


def test_create_competitor(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.commit()

    result = db.query(Competitor).one()
    assert result.owner.email == user.email


def test_create_signal(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.flush()

    signal = make_signal(competitor_id=competitor.id)
    db.add(signal)
    db.commit()

    result = db.query(Signal).one()
    assert result.url == "https://example.com/news/1"
    assert result.ai_processed is False


def test_signal_url_unique(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.flush()

    db.add(make_signal(competitor_id=competitor.id, url="https://example.com/dup"))
    db.commit()

    db.add(make_signal(competitor_id=competitor.id, url="https://example.com/dup"))
    with pytest.raises(IntegrityError):
        db.commit()


def test_create_action(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.flush()

    signal = make_signal(competitor_id=competitor.id)
    db.add(signal)
    db.flush()

    action = make_action(signal_id=signal.id)
    db.add(action)
    db.commit()

    result = db.query(Action).one()
    assert result.priority == Priority.medium
    assert result.status == Status.pending


def test_create_feedback(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.flush()

    signal = make_signal(competitor_id=competitor.id)
    db.add(signal)
    db.flush()

    action = make_action(signal_id=signal.id)
    db.add(action)
    db.flush()

    feedback = make_feedback(user_id=user.id, action_id=action.id)
    db.add(feedback)
    db.commit()

    result = db.query(Feedback).one()
    assert result.rating == "up"


def test_feedback_unique_per_user_action(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.flush()

    signal = make_signal(competitor_id=competitor.id)
    db.add(signal)
    db.flush()

    action = make_action(signal_id=signal.id)
    db.add(action)
    db.flush()

    db.add(make_feedback(user_id=user.id, action_id=action.id, rating="up"))
    db.commit()

    db.add(make_feedback(user_id=user.id, action_id=action.id, rating="down"))
    with pytest.raises(IntegrityError):
        db.commit()


def test_cascade_delete_user(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.commit()

    db.delete(user)
    db.commit()

    assert db.query(Competitor).count() == 0


def test_cascade_delete_competitor(db):
    user = make_user()
    db.add(user)
    db.flush()

    competitor = make_competitor(user_id=user.id)
    db.add(competitor)
    db.flush()

    signal = make_signal(competitor_id=competitor.id)
    db.add(signal)
    db.commit()

    db.delete(competitor)
    db.commit()

    assert db.query(Signal).count() == 0
