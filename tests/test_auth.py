from app.auth import login


def test_login():
    assert login("sara", "pw")
    assert not login("sara", "wrong")
