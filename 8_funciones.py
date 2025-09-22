def formatear(*palabras, sep=" - ", prefijo="", sufijo="", mayus=False):
    """
    Une N palabras con un separador (sep),
    opcionalmente agrega prefijo/sufijo y convierte a MAYÚS si mayus=True.
    """
    if not palabras:
        return ""
    texto = sep.join(str(p) for p in palabras)
    if mayus:
        texto = texto.upper()
    return f"{prefijo}{texto}{sufijo}"

# --- IUso de la función ---
print(formatear("html", "css", "js"))                          # html - css - js
print(formatear("python", "django", sep=" | ", prefijo="[", sufijo="]"))  # [python | django]
print(formatear("hola", "mundo", mayus=True))                  # HOLA - MUNDO

lista = ["uno", "dos", "tres"]
print(formatear(*lista, sep="/"))       