def calculate_simple_interest(principal, rate, time):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    
    return float(principal * rate * time / 100)

def calculate_compound_interest(principal, rate, time, n=1):
    if principal < 0 or rate < 0 or time < 0 or n <= 0 or not isinstance(n, int):
        raise ValueError("Некорректные аргументы")
    
    result = principal * (1 + rate / (100 * n))**(n * time)
    return float(result)

def calculate_tax(amount, tax_rate):
    if not (0 <= tax_rate <= 100):
        raise ValueError("Налоговая ставка должна быть от 0 до 100")
    if amount < 0:
        raise ValueError("Сумма не может быть отрицательной")
        
    return float(amount * tax_rate / 100)