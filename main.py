def get_value(obj, key):
    
    if isinstance(obj, dict):
        obj = {str(k): v for k, v in obj.items()}
        
    keys = key.split('/')
    current = obj

    for k in keys:
        if isinstance(current, dict) and k in current:
            current = current[k]
        elif isinstance(current, list) and k.isdigit():
            index = int(k)
            if 0 <= index < len(current):
                current = current[index]
            else:
                return None
        else:
            return None  


    return current

# 1. Nested dict 
obj1 = {"a": {"b": {"c": {"d": {"e": "final"}}}}}
print(get_value(obj1, "a/b/c/d/e"))  #  "final"
print(get_value(obj1, "a/b/x"))      #  None 

# 2. Dict + List 
obj2 = {
    "users": [
        {"id": 1, "info": {"name": "Toon", "role": "DevSecOps"}},
        {"id": 2, "info": {"name": "Joe", "role": "Cybersecurity"}}
    ]
}
print(get_value(obj2, "users/0/info/name"))  # "Toon"
print(get_value(obj2, "users/1/info/role"))  # "Cybersecurity"
print(get_value(obj2, "users/2/info/name"))  # None

# 3. Nested list
obj3 = {"matrix": [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]}
print(get_value(obj3, "matrix/1/0/1"))  # 6
print(get_value(obj3, "matrix/0/1/0"))  # 3

# 4. Boolean + None
obj4 = {"flag": {"isActive": True, "isDeleted": False, "meta": None}}
print(get_value(obj4, "flag/isActive"))  # True
print(get_value(obj4, "flag/isDeleted")) # False
print(get_value(obj4, "flag/meta"))      # None

# 5. List of dict + Missing key
obj5 = {"items": [{"name": "A"}, {"price": 200}, {"name": "C"}]}
print(get_value(obj5, "items/0/name"))  # "A"
print(get_value(obj5, "items/1/name"))  # None 
print(get_value(obj5, "items/5/name"))  # None 

# 6. Empty dict / Empty list
obj6 = {"data": {}, "list": []}
print(get_value(obj6, "data"))  # {}
print(get_value(obj6, "list"))  # []

# 7. duplicate nested key
obj7 = {"a": {"a": {"a": {"a": "final"}}}}
print(get_value(obj7, "a/a/a/a"))  # "final"

# 8. List in dictionary
obj8 = {
    "departments": {
        "dev": [{"id": 1, "name": "SecOps"}, {"id": 2, "name": "AI"}],
        "hr": [{"id": 3, "name": "Recruit"}]
    }
}
print(get_value(obj8, "departments/dev/1/name"))  # "AI"
print(get_value(obj8, "departments/hr/0/id"))     # 3

# 9. Deep nesting bool, list, None
obj9 = {
    "config": {
        "env": [
            {"name": "prod", "active": True, "meta": None},
            {"name": "staging", "active": False}
        ]
    }
}
print(get_value(obj9, "config/env/0/active"))  # True
print(get_value(obj9, "config/env/1/meta"))    # None 
print(get_value(obj9, "config/env/0/name"))    # "prod"
print(get_value(obj9, "config/env/2/name"))    # None 

# 10. Numeric key
obj10 = {123: {"456": {"789": "wow"}}}
print(get_value(obj10, "123"))          # {'456': {'789': 'wow'}}
print(get_value(obj10, "123/456/789"))  # "wow"
print(get_value(obj10, "123/456/abc"))  # None

# 11. All value type
obj11 = {"a": "abc","b": 123,"c": True , "d": False , "e": None, "f":["abc",456], "g":{"h":789,"i":"def"}}
print(get_value(obj11, "a")) # abc
print(get_value(obj11, "b")) # 123
print(get_value(obj11, "c")) # True
print(get_value(obj11, "d")) # False
print(get_value(obj11, "e")) # None
print(get_value(obj11, "f")) # ['abc', 456]
print(get_value(obj11, "f/0")) # abc
print(get_value(obj11, "f/1")) # 456
print(get_value(obj11, "g"))   # {'h': 789, 'i': 'def'}
print(get_value(obj11, "g/h")) # 789
print(get_value(obj11, "g/i")) # def
