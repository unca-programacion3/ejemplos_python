# listas
nums = [10, 20, 30, 40, 50]
print(nums[0], nums[-1])    # 10 50
print(nums[1:4])            # [20, 30, 40]
nums[2] = 999               # mutable
print(nums)                 # [10, 20, 999, 40, 50]
nums.sort()                 # [10, 20, 40, 50, 999]

# tuplas
tupla = (1, 2, 3)
# tupla[0] = 99  # ERROR: inmutable

r = range(1, 10, 2)
print(list(r))              # [1, 3, 5, 7, 9]

texto = "Python"
print(texto[0:3])           # 'Pyt'
# texto[0] = 'J'  # ERROR: str es inmutable

# Comprensión: cuadrados pares
cuadrados_pares = [n*n for n in nums if n % 2 == 0]
print(cuadrados_pares)
