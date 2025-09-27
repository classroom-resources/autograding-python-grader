import pytest
from example_parametrized import plus1

params = [
    pytest.param(1, 2, id="test1"),
    pytest.param(2, 3, id="test2"),
    pytest.param(3, 4, id="test3"),
]

@pytest.mark.parametrize(("x", "y"), params)
def test_plus1_parameter(x, y):
    assert plus1(x) == y

def test_unparametrized(x=1,y=2):
    assert x+1

if __name__ == '__main__':
    pytest.main()
