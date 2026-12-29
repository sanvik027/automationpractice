
import pytest


def test_one_plus_one_equals_two():
    assert 1 + 1 == 2

def test_one_plus_two_equals_three():
    a =1
    b =2
    c= 3
    assert a + b == c

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError) as e:
        result =    1 / 0

        assert 'divison by zero' in str(e.value)

products =[
    (2,3,6),
    (1,99,99),
    (0,5,0),
    (-1,8,-8),
    (2.5,4.5,11.25)
]
@pytest.mark.parametrize('a,b, product', products)
def test_multiplication(a,b,product):
    assert a * b == product

    
