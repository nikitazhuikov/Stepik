def uppercase_elements(func):
    def wrapper(*args, **kwargs):
        res = func(*args, **kwargs)
        
        # Определяем тип коллекции и создаем новую коллекцию того же типа
        if isinstance(res, list):
            new_res = []
            for item in res:
                if isinstance(item, str):
                    new_res.append(item.upper())
                else:
                    new_res.append(item)
            return new_res
            
        elif isinstance(res, tuple):
            new_res = []
            for item in res:
                if isinstance(item, str):
                    new_res.append(item.upper())
                else:
                    new_res.append(item)
            return tuple(new_res)
            
        elif isinstance(res, dict):
            new_res = {}
            for key, value in res.items():
                # Преобразуем ключ если он строка
                new_key = key.upper() if isinstance(key, str) else key
                # Преобразуем значение если оно строка
                new_value = value.upper() if isinstance(value, str) else value
                new_res[new_key] = new_value
            return new_res
            
        elif isinstance(res, set):
            new_res = set()
            for item in res:
                if isinstance(item, str):
                    new_res.add(item.upper())
                else:
                    new_res.add(item)
            return new_res
            
        else:
            # Если это не коллекция, возвращаем как есть
            return res

    return wrapper

@uppercase_elements
def my_func():
    return {'one': 1, 'two': 2, 3: 'three'}

print(my_func())

