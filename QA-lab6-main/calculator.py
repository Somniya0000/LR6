class Calculator:
    """Класс калькулятора"""
    
    def add(self, a, b):
        """
        Сложение двух чисел
        
        Args:
            a: первое число
            b: второе число
            
        Returns:
            Сумма a и b
        """
        return a + b
    
    def divide(self, a, b):
        """
        Деление двух чисел
        
        Args:
            a: делимое
            b: делитель
            
        Returns:
            Результат деления a на b
            
        Raises:
            ZeroDivisionError: если делитель равен 0
        """
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b
    
    def is_prime_number(self, n):
        """
        Проверка, является ли число простым
        
        Args:
            n: число для проверки
            
        Returns:
            True если число простое, иначе False
        """
        if not isinstance(n, int) or n <= 1:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        # Проверяем делители до квадратного корня из n
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True