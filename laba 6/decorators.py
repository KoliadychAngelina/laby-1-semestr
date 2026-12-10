from functools import wraps

def string_to_char_list(func):
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return list(result)
        return result
        
    return wrapper
