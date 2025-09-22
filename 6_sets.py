datos = [3, 3, 2, 1, 2, 4]
s = set(datos)
print(s)                      # {1, 2, 3, 4} (orden no garantizado)

s.add(5)
s.discard(99)                 # no lanza error aunque no esté el elemento, a diferencia de remove()
# s.remove(99)               # esto sí lanzaría KeyError
print(3 in s, 99 in s)        # True False

a = {1, 2, 3}
b = {3, 4, 5}
print("Unión:", a | b)        # {1,2,3,4,5}
print("Inter:", a & b)        # {3}
print("Dif a-b:", a - b)      # {1,2}
print("Dif sim:", a ^ b)      # {1,2,4,5}
