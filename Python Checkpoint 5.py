# Cree un bucle For de Python
for i in range(5):
    print(i)

# Cree una función de Python llamada suma que tome 3 argumentos y devuelva la suma de los 3
def sum(a, b, c):
    return a + b + c

result = sum(5, 10, 15)
print(result)

# Cree una función lambda con la misma funcionalidad que la función de suma que acaba de crear
sum_lambda = lambda a, b, c: a + b + c

print(sum_lambda(5, 10, 15)) 

# Utilizando la siguiente lista y variable, determine si el valor de la variable coincide o no con un valor de la lista. *Sugerencia, si es necesario, utilice un bucle for in y el operador in 
# nombre = 'Enrique'
# lista_nombre = 'Jessica', 'Paul', 'George', 'Henry', 'Adán' 
nombre = 'Enrique'
lista_nombre = ('Jessica', 'Paul', 'George', 'Henry', 'Adán')

if nombre in lista_nombre:
    print(nombre, "está en la lista.")
else:
    print(nombre, "no está en la lista.")