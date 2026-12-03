from functools import wraps


def remove_spaces(func):
    """Декоратор: видаляє всі пробіли з рядка, який повертає функція."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return result.replace(" ", "")
        return result
    return wrapper