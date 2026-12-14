def add(a, b):
    return a + b


def subtract(a, b):
    return abs(a - b)  # BUG: 負數結果會變正數


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b  # BUG: 沒有處理除以 0 (拋 ZeroDivisionError 而非 ValueError)
