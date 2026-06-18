import pytest
from cod import firsttest  

def test_good(): #тест для успешного выполнения
    assert firsttest(2, 5, 1) ==pytest.approx(0.88629436) #approx для сравнения безопасного, а то слетает

def test_zero():#тест в случае деления на ноль
    assert firsttest(1, 5, 5) =='деление на ноль'

def test_root():#в случае отрицательного под корнем
    assert firsttest(1, 2, 4) =='ошибка в подкорневом/подлогарифмическом выражении'

def test_log(): #также про логарифм
    assert firsttest(-2, 5, 1) =='ошибка в подкорневом/подлогарифмическом выражении'

def test_wrongtype(): #неправильный тип данных при вводе строки
    assert firsttest('2', 5, 1) =='ошибка типов данных'

def test_complex_(): #неправильный тип данных при вводе комплексного числа
    assert firsttest(complex(2, 3), 5, 1) =='ошибка типов данных' 