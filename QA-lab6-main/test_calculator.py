import pytest
from calculator import Calculator


class TestCalculator:
    """Тесты для класса Calculator"""
    
    @pytest.fixture
    def calc(self):
        """Фикстура для создания экземпляра калькулятора"""
        return Calculator()

    # Тесты для метода add
    @pytest.mark.parametrize("a, b, expected", [
        (2, 3, 5),           # положительные числа
        (-2, -3, -5),        # отрицательные числа
        (0, 5, 5),           # ноль + положительное
        (5, 0, 5),           # положительное + ноль
        (-5, 10, 5),         # отрицательное + положительное
        (2.5, 3.5, 6.0),     # дробные числа
        (0, 0, 0),           # оба нуля
        (1000000, 2000000, 3000000),  # большие числа
    ])
    def test_add(self, calc, a, b, expected):
        """Тестирование сложения с различными наборами данных"""
        result = calc.add(a, b)
        assert result == expected, f"Ожидалось {expected}, получено {result}"

    # Тесты для метода divide
    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5),          # целочисленное деление
        (5, 2, 2.5),         # деление с остатком
        (0, 5, 0),           # ноль в числителе
        (-10, 2, -5),        # отрицательное в числителе
        (10, -2, -5),        # отрицательное в знаменателе
        (1, 3, 1/3),         # дробный результат
        (2.5, 0.5, 5.0),     # дробные числа
    ])
    def test_divide_normal_cases(self, calc, a, b, expected):
        """Тестирование деления в нормальных случаях"""
        result = calc.divide(a, b)
        assert result == expected, f"Ожидалось {expected}, получено {result}"

    def test_divide_by_zero(self, calc):
        """Тестирование деления на ноль - проверка исключения"""
        with pytest.raises(ZeroDivisionError) as exc_info:
            calc.divide(10, 0)
        
        assert "Деление на ноль невозможно" in str(exc_info.value)
        print("Исключение ZeroDivisionError корректно обрабатывается")

    @pytest.mark.parametrize("b", [0, 0.0, -0.0])
    def test_divide_by_zero_variations(self, calc, b):
        """Тестирование деления на различные формы нуля"""
        with pytest.raises(ZeroDivisionError):
            calc.divide(10, b)

    # Тесты для метода is_prime_number
    @pytest.mark.parametrize("n, expected", [
        (2, True),           # наименьшее простое
        (3, True),           # простое
        (17, True),          # простое
        (97, True),          # большое простое
        (4, False),          # составное
        (9, False),          # составное
        (15, False),         # составное
        (1, False),          # граничный случай
        (0, False),          # ноль
        (-5, False),         # отрицательное
        (-17, False),        # отрицательное
        (100, False),        # четное составное
        (49, False),         # квадрат простого
    ])
    def test_is_prime_number(self, calc, n, expected):
        """Тестирование проверки простых чисел"""
        result = calc.is_prime_number(n)
        assert result == expected, f"Ожидалось {expected} для числа {n}, получено {result}"

    # Дополнительные тесты для граничных случаев
    @pytest.mark.parametrize("n", [-1, 0, 1])
    def test_is_prime_number_edge_cases(self, calc, n):
        """Тестирование граничных случаев для простых чисел"""
        result = calc.is_prime_number(n)
        assert result is False, f"Число {n} не должно быть простым"

    # Тесты с плавающей точкой для is_prime_number
    @pytest.mark.parametrize("n", [2.5, 3.7, 10.0])
    def test_is_prime_number_with_floats(self, calc, n):
        """Тестирование с дробными числами (должны возвращать False)"""
        result = calc.is_prime_number(n)
        assert result is False, f"Дробное число {n} не должно быть простым"

if __name__ == "__main__":
    # Простой запуск тестов без pytest
    calc = Calculator()
    
    print("Запуск базовых тестов калькулятора...")
    
    # Тесты add
    assert calc.add(2, 3) == 5
    print("add(2, 3) = 5")
    
    # Тесты divide
    assert calc.divide(10, 2) == 5
    print("✓ divide(10, 2) = 5")
    
    # Тест исключения
    try:
        calc.divide(10, 0)
        assert False, "Ожидалось исключение ZeroDivisionError"
    except ZeroDivisionError:
        print("divide(10, 0) вызывает ZeroDivisionError")
    
    # Тесты is_prime_number
    assert calc.is_prime_number(7) is True
    print("is_prime_number(7) = True")
    
    assert calc.is_prime_number(4) is False
    print("is_prime_number(4) = False")
    
    print("Все базовые тесты пройдены! ")