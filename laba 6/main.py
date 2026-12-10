from decorators import string_to_char_list

@string_to_char_list
def get_greeting(name: str) -> str:
    return f"Привіт, {name}!"
    
if __name__ == "__main__":
    output = get_greeting("Angelina")
    print("Результат:", output)
    print("Тип даних:", type(output))
    
