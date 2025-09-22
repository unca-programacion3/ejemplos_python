def uppercase_decorator(funcion):
    def wrapper():
        resultado = funcion()
        resultado_mayusculas = resultado.upper()
        return resultado_mayusculas

    return wrapper


@uppercase_decorator
def decir_hola():
    return "Hola que tal?"


print(decir_hola())
