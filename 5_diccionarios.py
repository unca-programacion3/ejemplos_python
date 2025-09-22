persona = {"nombre": "Ana", "edad": 22}
print(persona["nombre"])           # acceso directo
print(persona.get("email", "N/D")) # acceso seguro

persona["edad"] = 23               # actualiza
persona["email"] = "ana@ej.com"    # inserta
print(persona)

# Recorrer
for k, v in persona.items():
    print(k, "->", v)


precios = {"teclado": 12000, "mouse": 8000, "monitor": 120000}
iva = 1.21

precios_con_iva = {k: round(v * iva, 2) for k, v in precios.items() if v >= 10000}
print(precios_con_iva)  # {'teclado': 14520.0, 'monitor': 145200.0}

