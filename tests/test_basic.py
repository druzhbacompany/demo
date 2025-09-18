from demo_pkg import hello


def test_hello():
    assert "Hello, Nikita!" in hello("Nikita")
