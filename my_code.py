def HelloWorld(name):
    name = str(name)
    if not name.isalpha():
        raise ValueError("Name must contain only alphabetic characters.")
    print(f"Hello, {name}!")