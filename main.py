import safe_input

name = safe_input.safe_str("Введите ваше имя: ",default="Адель")
age = safe_input.safe_int("Введите возраст (от 18): ", 18)
height = safe_input.safe_float("Введите ваш рост: ", min_value = 1, max_value=300)

print(f"Здравствуйте, {name}! Ваш возраст: {age}, рост: {height}")