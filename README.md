## ¿Qué es un condicional en Python?

Un **condicional** es una estructura de programación que permite a un programa tomar decisiones. Le indica al ordenador:

> **"Si esta condición es verdadera, haz una cosa. Si no, haz otra diferente."**

Puedes compararlo con las decisiones que tomamos en la vida cotidiana. Por ejemplo:

- Si está lloviendo, llevo un paraguas.
- Si has terminado los deberes, puedes jugar a los videojuegos.
- Si el semáforo está en verde, puedes conducir.

La decisión depende de si una condición es **verdadera (True)** o **falsa (False)**. Python funciona exactamente de la misma manera.

### ¿Qué es una condición?

Una **condición** es simplemente una expresión que Python evalúa para comprobar si es **verdadera (True)** o **falsa (False)**.

Por ejemplo:

```python
age >= 18
```

Esta expresión pregunta:

> **"¿Es el valor de `age` mayor o igual que 18?"**

Si la respuesta es **True**, Python ejecuta un bloque de código. Si la respuesta es **False**, omitirá ese bloque y podrá ejecutar otro diferente.

### La instrucción `if`

El condicional más sencillo utiliza la palabra clave `if`.

```python
age = 20

if age >= 18:
    print("Eres mayor de edad.")
```

### ¿Cómo funciona?

- `age = 20` crea una variable llamada `age` y almacena el valor `20`.
- `if age >= 18:` pregunta si el valor almacenado en `age` es mayor o igual que `18`.
- Los dos puntos (`:`) indican a Python que las instrucciones pertenecientes al `if` vienen a continuación.
- La línea con sangría (`print(...)`) solo se ejecutará si la condición es **True**.

Como `20` es mayor que `18`, el programa mostrará:

```text
Eres mayor de edad.
```

---

### La instrucción `else`

En muchas ocasiones queremos que el programa haga algo cuando la condición sea **False**. Para ello, Python utiliza la palabra clave `else`.

```python
age = 15

if age >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")
```

Como `15` **no** es mayor o igual que `18`, el resultado será:

```text
Eres menor de edad.
```

La instrucción `else` actúa como una opción por defecto cuando la condición del `if` no se cumple.

---

### La instrucción `elif`

Si necesitas comprobar más de una condición, puedes utilizar `elif`, que significa **"else if"** ("si no, si...").

```python
age = 16

if age >= 18:
    print("Eres mayor de edad.")
elif age >= 13:
    print("Eres adolescente.")
else:
    print("Eres un niño.")
```

Python comprueba las condiciones en orden:

1. ¿Es `age` mayor o igual que 18?
2. Si no lo es, ¿es mayor o igual que 13?
3. Si ninguna de las condiciones anteriores se cumple, ejecuta el bloque `else`.

Como la edad es `16`, el resultado será:

```text
Eres adolescente.
```

---

### ¿Por qué son útiles los condicionales?

Los condicionales permiten que un programa responda de forma diferente según la información que recibe. Sin ellos, todos los programas ejecutarían siempre las mismas instrucciones, independientemente de la situación.

Algunos usos habituales son:

- Comprobar si un usuario ha introducido la contraseña correcta.
- Determinar si un estudiante ha aprobado o suspendido un examen.
- Mostrar diferentes menús según si un usuario es administrador o un usuario normal.
- Tomar decisiones en un videojuego, por ejemplo, comprobar si un personaje tiene suficiente vida para continuar.

Por ejemplo:

```python
password = "python123"

if password == "python123":
    print("Acceso concedido.")
else:
    print("Acceso denegado.")
```

En este caso, el operador `==` comprueba si dos valores son iguales. Si la contraseña es correcta, se concede el acceso; de lo contrario, el acceso es denegado.

---

## ¿Cuáles son los diferentes tipos de bucles en Python? ¿Por qué son útiles?

Un **bucle** (también llamado *loop* en inglés) es una estructura de programación que permite **repetir un bloque de código varias veces sin tener que escribirlo una y otra vez**.

Puedes imaginar un bucle como una instrucción que le dice al ordenador:

> **"Repite esta tarea hasta que ocurra algo"** o **"Repite esta tarea para cada elemento de una lista."**

Los bucles son muy útiles porque hacen que los programas sean más cortos, fáciles de leer y mucho más eficientes. Por ejemplo, si un programa tiene que mostrar el nombre de **1.000 usuarios**, sería muy poco práctico escribir la instrucción `print()` 1.000 veces. En su lugar, podemos utilizar un bucle para repetir esa acción automáticamente.

Python dispone principalmente de **dos tipos de bucles**:

- `for`
- `while`

---

## El bucle `for`

El bucle `for` se utiliza cuando queremos recorrer una colección de elementos, como una lista, o cuando sabemos aproximadamente cuántas veces queremos repetir una acción.

Por ejemplo, imaginemos que tenemos una lista con tres marcas de coches:

```python
coches = ["BMW", "Volkswagen", "Porsche"]
```

Si quisiéramos mostrar cada marca por pantalla sin utilizar un bucle, tendríamos que escribir:

```python
print("BMW")
print("Volkswagen")
print("Porsche")
```

Aunque solo son tres elementos, imagina tener una lista con cientos o miles de coches. Escribir una línea para cada uno sería muy lento e innecesario.

Con un bucle `for`, podemos hacerlo de una forma mucho más sencilla:

```python
coches = ["BMW", "Volkswagen", "Porsche"]

for coche in coches:
    print(coche)
```

### ¿Cómo funciona?

- `coches` es una **lista**, es decir, una colección de varios elementos.
- `for coche in coches:` le dice a Python:
  > "Toma un elemento de la lista `coches`, guárdalo temporalmente en la variable `coche` y ejecuta el código que está debajo."
- `print(coche)` muestra el elemento actual.

El resultado será:

```text
BMW
Volkswagen
Porsche
```

El bucle repetirá automáticamente el proceso hasta que haya recorrido todos los elementos de la lista.

---

## El bucle `while`

El bucle `while` funciona de una manera diferente.

En lugar de recorrer una lista, **repite un bloque de código mientras una condición sea verdadera (`True`)**.

Por ejemplo:

```python
intentos = 3

while intentos > 0:
    print("Intentos restantes:", intentos)
    intentos -= 1
```

### ¿Cómo funciona?

- `intentos = 3` crea una variable llamada `intentos` con el valor `3`.
- `while intentos > 0:` pregunta:
  > "¿El número de intentos es mayor que cero?"
- Mientras la respuesta sea **True**, el código seguirá ejecutándose.
- `intentos -= 1` resta uno al valor de `intentos` en cada repetición.

El resultado será:

```text
Intentos restantes: 3
Intentos restantes: 2
Intentos restantes: 1
```

Cuando `intentos` llega a `0`, la condición deja de cumplirse y el bucle termina automáticamente.

---

## ¿Qué es un bucle infinito?

Cuando utilizamos un bucle `while`, es muy importante que la condición pueda llegar a ser **False** en algún momento.

Por ejemplo, este código tiene un problema:

```python
contador = 1

while contador > 0:
    print(contador)
```

Como el valor de `contador` nunca cambia, la condición `contador > 0` siempre será verdadera.

El programa seguirá ejecutándose sin detenerse nunca. Esto se conoce como un **bucle infinito**.

Para evitarlo, normalmente modificamos la variable dentro del propio bucle:

```python
contador = 5

while contador > 0:
    print(contador)
    contador -= 1
```

Ahora el contador disminuirá hasta llegar a cero y el programa finalizará correctamente.

---

## ¿Cuándo utilizar cada tipo de bucle?

En general:

- Utiliza un **bucle `for`** cuando quieras recorrer una lista, una colección de datos o cuando conozcas aproximadamente cuántas veces debe repetirse una acción.
- Utiliza un **bucle `while`** cuando no sepas exactamente cuántas repeticiones serán necesarias y quieras que el programa continúe ejecutándose mientras se cumpla una condición.

---

# ¿Qué es una lista por comprensión en Python?

Una **lista por comprensión** (en inglés, *list comprehension*) es una forma **más corta, clara y elegante** de crear una lista en Python.

En lugar de escribir varias líneas de código utilizando un bucle `for`, una lista por comprensión permite construir una lista completa en una sola línea.

---

# Antes de entender una lista por comprensión

Primero debemos entender algunos conceptos básicos.

## ¿Qué es una lista?

Una **lista** es una estructura de datos que permite almacenar varios valores dentro de una sola variable.

Por ejemplo:

```python
numeros = [1, 2, 3, 4, 5]
```

En este caso:

- `numeros` es el nombre de la variable.
- `[ ]` indican que estamos creando una lista.
- Cada número es un **elemento** de la lista.

La lista contiene cinco elementos.

---

## ¿Qué es un bucle `for`?

Un **bucle** (o ciclo) es una instrucción que repite una acción varias veces.

El bucle `for` recorre uno por uno los elementos de una lista.

Ejemplo:

```python
numeros = [1, 2, 3]

for numero in numeros:
    print(numero)
```

Salida:

```
1
2
3
```

Veamos qué significa cada parte.

```python
for numero in numeros:
```

- **for** → indica que comienza un bucle.
- **numero** → es una variable temporal que toma el valor de cada elemento.
- **in** → significa "dentro de" o "recorriendo".
- **numeros** → es la lista que queremos recorrer.

Python hace esto automáticamente:

Primera vuelta:

```python
numero = 1
```

Segunda vuelta:

```python
numero = 2
```

Tercera vuelta:

```python
numero = 3
```

---

# Crear una lista usando un bucle

Supongamos que queremos crear una lista con los cuadrados de los números del 1 al 5.

Podemos hacerlo así:

```python
cuadrados = []

for numero in [1, 2, 3, 4, 5]:
    cuadrados.append(numero ** 2)

print(cuadrados)
```

Resultado:

```python
[1, 4, 9, 16, 25]
```

---

## ¿Qué significa `append()`?

`append()` es un **método** de las listas.

Un **método** es una función que pertenece a un objeto y realiza una acción específica.

`append()` significa **añadir un elemento al final de la lista**.

Ejemplo:

```python
frutas = []

frutas.append("manzana")
frutas.append("pera")
frutas.append("plátano")

print(frutas)
```

Resultado:

```python
['manzana', 'pera', 'plátano']
```

Cada vez que usamos `append()`, el nuevo elemento se coloca al final de la lista.

---

## ¿Qué significa `**`?

El operador `**` representa una **potencia**.

Por ejemplo:

```python
2 ** 2
```

significa:

```
2² = 4
```

Otro ejemplo:

```python
3 ** 2
```

es:

```
3² = 9
```

Y:

```python
5 ** 3
```

es:

```
5³ = 125
```

---

# El mismo ejemplo usando una lista por comprensión

Todo el código anterior puede escribirse de forma mucho más sencilla:

```python
cuadrados = [numero ** 2 for numero in [1, 2, 3, 4, 5]]
```

Resultado:

```python
[1, 4, 9, 16, 25]
```

Hemos obtenido exactamente el mismo resultado, pero utilizando una sola línea.

---

# Sintaxis general

La estructura de una lista por comprensión es:

```python
[expresión for variable in colección]
```

Cada parte tiene un significado.

## expresión

Es el valor que queremos guardar en la nueva lista.

Puede ser:

```python
numero
```

o

```python
numero ** 2
```

o

```python
numero + 10
```

o cualquier otra operación.

---

## variable

Es una variable temporal que toma cada elemento de la colección.

Ejemplo:

```python
for numero in numeros
```

Aquí:

```python
numero
```

va tomando uno a uno todos los valores.

---

## colección

Es el conjunto de datos que queremos recorrer.

Puede ser:

```python
[1, 2, 3]
```

o

```python
numeros
```

o incluso un rango de números usando `range()`.

---

# Ejemplo paso a paso

Lista original:

```python
numeros = [1, 2, 3]
```

Lista por comprensión:

```python
dobles = [numero * 2 for numero in numeros]
```

Python hace esto internamente:

Primer elemento:

```python
1 * 2 = 2
```

Segundo:

```python
2 * 2 = 4
```

Tercero:

```python
3 * 2 = 6
```

Resultado:

```python
[2, 4, 6]
```

---

# Comparación

Forma tradicional:

```python
dobles = []

for numero in numeros:
    dobles.append(numero * 2)
```

Lista por comprensión:

```python
dobles = [numero * 2 for numero in numeros]
```

Ambas hacen exactamente lo mismo.

La segunda simplemente necesita menos código.

---

# Usando `range()`

Muchas veces queremos trabajar con una secuencia de números consecutivos.

Para ello usamos:

```python
range()
```

`range()` genera una secuencia de números.

Ejemplo:

```python
range(5)
```

produce:

```
0
1
2
3
4
```

Observa que **el último número no se incluye**.

---

Podemos combinarlo con una lista por comprensión:

```python
cuadrados = [x ** 2 for x in range(6)]
```

Resultado:

```python
[0, 1, 4, 9, 16, 25]
```

---

# Añadiendo una condición

Las listas por comprensión también pueden incluir condiciones usando `if`.

Ejemplo:

Queremos únicamente los números pares.

```python
pares = [x for x in range(10) if x % 2 == 0]
```

Resultado:

```python
[0, 2, 4, 6, 8]
```

---

## ¿Qué significa `%`?

El símbolo `%` es el **operador módulo**.

Calcula el **resto** de una división.

Por ejemplo:

```python
7 % 2
```

Resultado:

```
1
```

porque:

```
7 ÷ 2 = 3
```

y sobra:

```
1
```

Otro ejemplo:

```python
8 % 2
```

Resultado:

```
0
```

porque la división es exacta.

---

Por eso:

```python
x % 2 == 0
```

significa:

> "El resto al dividir entre 2 es cero."

Es decir, el número es **par**.

---

# Otro ejemplo

Queremos convertir todas las palabras a mayúsculas.

```python
palabras = ["python", "java", "c++"]

mayusculas = [palabra.upper() for palabra in palabras]

print(mayusculas)
```

Resultado:

```python
['PYTHON', 'JAVA', 'C++']
```

---

## ¿Qué significa `upper()`?

`upper()` es un método de las cadenas de texto (*strings*).

Convierte todas las letras en mayúsculas.

Ejemplo:

```python
"hola".upper()
```

Resultado:

```python
'HOLA'
```

---

# Otro ejemplo

Crear una lista con la longitud de cada palabra.

```python
palabras = ["sol", "montaña", "Python"]

longitudes = [len(palabra) for palabra in palabras]

print(longitudes)
```

Resultado:

```python
[3, 8, 6]
```

---

## ¿Qué significa `len()`?

`len()` es una función que devuelve la cantidad de elementos.

Para una palabra devuelve el número de caracteres.

Ejemplo:

```python
len("Python")
```

Resultado:

```python
6
```

---

# Ventajas de las listas por comprensión

- Requieren menos código.
- Son fáciles de leer cuando son sencillas.
- Son una característica muy utilizada en Python.
- Suelen ser más rápidas que construir listas usando `append()` dentro de un bucle.

---

# ¿Cuándo usarlas?

Las listas por comprensión son ideales cuando queremos:

- Crear una nueva lista.
- Modificar cada elemento de otra lista.
- Filtrar elementos mediante una condición.

Si la operación es muy compleja o difícil de leer, suele ser mejor utilizar un bucle `for` tradicional.

---

# ¿Qué es un argumento en Python?

Un **argumento** es un **valor** que se le proporciona a una **función** cuando la llamamos para que pueda realizar una tarea.

Los argumentos permiten que una misma función pueda trabajar con diferentes datos sin necesidad de crear una función nueva cada vez.

---

# Antes de entender qué es un argumento

Primero debemos comprender algunos conceptos básicos.

## ¿Qué es una función?

Una **función** es un bloque de código que realiza una tarea específica.

En lugar de escribir el mismo código muchas veces, podemos escribirlo una sola vez dentro de una función y utilizarla cuando la necesitemos.

Algunas funciones ya vienen incluidas en Python, mientras que otras podemos crearlas nosotros mismos.

Por ejemplo, la función:

```python
print("Hola")
```

muestra un mensaje en la pantalla.

---

## ¿Qué significa llamar a una función?

**Llamar a una función** significa decirle a Python que queremos ejecutar esa función.

Por ejemplo:

```python
print("Hola")
```

Aquí estamos llamando a la función `print()`.

Cuando Python llega a esta línea, ejecuta la función y muestra el texto.

---

# ¿Qué es un argumento?

Un **argumento** es el valor que colocamos entre los paréntesis de una función cuando la llamamos.

Por ejemplo:

```python
print("Hola")
```

Aquí:

```python
"Hola"
```

es el argumento.

La función `print()` utiliza ese argumento para saber qué debe mostrar en la pantalla.

---

Otro ejemplo:

```python
print(10)
```

El argumento es:

```python
10
```

Python imprimirá:

```
10
```

---

También podemos pasar una variable como argumento.

```python
nombre = "Carlos"

print(nombre)
```

Aquí el argumento es:

```python
nombre
```

La función obtiene el valor almacenado en la variable y muestra:

```
Carlos
```

---

# ¿Por qué existen los argumentos?

Imagina una calculadora.

Si pulsas el botón de sumar, la calculadora necesita saber **qué números** quieres sumar.

Los argumentos son precisamente esos datos que recibe una función para poder trabajar.

Sin argumentos, muchas funciones no sabrían qué hacer.

---

# Ejemplo con la función `len()`

La función:

```python
len()
```

calcula la cantidad de elementos que tiene un objeto.

Ejemplo:

```python
len("Python")
```

Aquí:

```python
"Python"
```

es el argumento.

La función cuenta las letras.

Resultado:

```python
6
```

---

Otro ejemplo:

```python
len([10, 20, 30, 40])
```

El argumento es la lista:

```python
[10, 20, 30, 40]
```

Resultado:

```python
4
```

porque la lista tiene cuatro elementos.

---

# Ejemplo con `max()`

La función:

```python
max()
```

devuelve el valor más grande.

```python
max(5, 9, 2)
```

Los argumentos son:

```python
5
9
2
```

Resultado:

```python
9
```

---

# Ejemplo con `round()`

La función:

```python
round()
```

redondea un número.

```python
round(3.78)
```

El argumento es:

```python
3.78
```

Resultado:

```python
4
```

---

# Crear nuestra propia función

También podemos crear funciones.

Ejemplo:

```python
def saludar(nombre):
    print("Hola", nombre)
```

Veamos qué significa cada parte.

```python
def
```

indica que vamos a definir una función.

---

```python
saludar
```

es el nombre de la función.

---

```python
(nombre)
```

contiene un **parámetro**.

Es importante entender que un **parámetro no es lo mismo que un argumento**.

---

# ¿Qué es un parámetro?

Un **parámetro** es una variable que aparece cuando definimos una función.

Por ejemplo:

```python
def saludar(nombre):
```

Aquí:

```python
nombre
```

es un parámetro.

Todavía no tiene un valor.

Simplemente indica que la función espera recibir un dato.

---

# ¿Qué es un argumento entonces?

Cuando llamamos a la función sí proporcionamos un valor.

```python
saludar("Ana")
```

Aquí:

```python
"Ana"
```

es el argumento.

Python hace internamente algo parecido a esto:

```python
nombre = "Ana"
```

Después ejecuta:

```python
print("Hola", nombre)
```

Resultado:

```
Hola Ana
```

---

# Otro ejemplo

```python
def cuadrado(numero):
    print(numero ** 2)
```

Aquí:

```python
numero
```

es el parámetro.

Cuando llamamos a la función:

```python
cuadrado(5)
```

el argumento es:

```python
5
```

Python sustituye:

```python
numero
```

por:

```python
5
```

y ejecuta:

```python
5 ** 2
```

Resultado:

```python
25
```

---

# Parámetro vs argumento

Esta diferencia suele confundir a los principiantes.

| Parámetro | Argumento |
|-----------|-----------|
| Se escribe al definir la función. | Se escribe al llamar a la función. |
| Es una variable. | Es el valor que recibe esa variable. |
| Solo existe dentro de la función. | Puede ser un número, texto, lista o variable. |

Ejemplo:

```python
def sumar(a, b):
    print(a + b)
```

Aquí:

```python
a
```

y

```python
b
```

son parámetros.

Cuando hacemos:

```python
sumar(3, 7)
```

los argumentos son:

```python
3
```

y

```python
7
```

Python hace internamente:

```python
a = 3
b = 7
```

Después ejecuta:

```python
print(a + b)
```

Resultado:

```python
10
```

---

# Los argumentos pueden ser de muchos tipos

Un argumento puede ser prácticamente cualquier tipo de dato.

## Un número

```python
print(42)
```

Argumento:

```python
42
```

---

## Un texto

```python
print("Hola")
```

Argumento:

```python
"Hola"
```

---

## Una variable

```python
edad = 25

print(edad)
```

Argumento:

```python
edad
```

---

## Una lista

```python
numeros = [3, 8, 1]

print(numeros)
```

Argumento:

```python
numeros
```

---

## Una operación

Python primero calcula la operación y luego pasa el resultado como argumento.

```python
print(5 + 7)
```

Python calcula:

```python
12
```

Después ejecuta:

```python
print(12)
```

---

# Funciones con varios argumentos

Muchas funciones reciben más de un argumento.

Ejemplo:

```python
print("Hola", "Mundo")
```

Hay dos argumentos:

```python
"Hola"
```

y

```python
"Mundo"
```

Resultado:

```
Hola Mundo
```

---

Otro ejemplo:

```python
max(4, 8, 12, 6)
```

Hay cuatro argumentos.

Resultado:

```python
12
```

---

# ¿Qué ocurre si faltan argumentos?

Supongamos que tenemos:

```python
def sumar(a, b):
    print(a + b)
```

Si escribimos:

```python
sumar(5)
```

Python genera un error porque la función esperaba dos argumentos y solo recibió uno.

---

# ¿Qué ocurre si sobran argumentos?

Si hacemos:

```python
sumar(5, 8, 10)
```

también aparecerá un error.

La función esperaba dos argumentos y recibió tres.

---

# ¿Qué es una función Lambda en Python?

Una **función lambda** (también llamada **función anónima**) es una forma de crear una función **pequeña y sencilla** en una sola línea de código.

Se utiliza cuando la función es muy simple y normalmente solo se va a usar una vez o en un lugar específico del programa.

Aunque las funciones lambda son muy útiles, **no suelen ser lo primero que aprende un principiante**. Antes de entenderlas, es importante comprender qué es una función normal.

---

# Antes de entender una función lambda

## ¿Qué es una función?

Una **función** es un bloque de código que realiza una tarea específica.

La ventaja de una función es que podemos escribir el código una sola vez y utilizarlo todas las veces que queramos.

Por ejemplo:

```python
def saludar():
    print("Hola")
```

Esta función simplemente muestra el mensaje:

```
Hola
```

Para ejecutarla debemos llamarla:

```python
saludar()
```

Resultado:

```
Hola
```

---

# ¿Qué significa `def`?

La palabra reservada:

```python
def
```

significa **definir una función**.

Cada vez que escribimos:

```python
def nombre_funcion():
```

le estamos diciendo a Python:

> "Voy a crear una nueva función."

---

# Funciones con parámetros

Las funciones también pueden recibir información.

Ejemplo:

```python
def saludar(nombre):
    print("Hola", nombre)
```

Aquí:

```python
nombre
```

es un **parámetro**.

Cuando llamamos a la función:

```python
saludar("Ana")
```

El argumento es:

```python
"Ana"
```

Resultado:

```
Hola Ana
```

---

# Funciones que devuelven un valor

Muchas funciones calculan algo y devuelven un resultado.

Ejemplo:

```python
def cuadrado(numero):
    return numero ** 2
```

Aquí aparece una palabra nueva.

---

# ¿Qué significa `return`?

La palabra:

```python
return
```

significa:

> "Devuelve este valor."

Por ejemplo:

```python
def cuadrado(numero):
    return numero ** 2
```

Si llamamos:

```python
resultado = cuadrado(5)
```

Python calcula:

```python
5 ** 2
```

Resultado:

```python
25
```

Ese valor vuelve a quien llamó a la función.

---

# El mismo ejemplo paso a paso

```python
def cuadrado(numero):
    return numero ** 2
```

Llamamos:

```python
cuadrado(4)
```

Python hace internamente:

```python
numero = 4
```

Después calcula:

```python
4 ** 2
```

Obtiene:

```python
16
```

Y finalmente:

```python
return 16
```

---

# ¿Qué es una función lambda?

Una función lambda hace exactamente lo mismo que una función normal, pero utilizando una sintaxis mucho más corta.

La función anterior:

```python
def cuadrado(numero):
    return numero ** 2
```

puede escribirse como:

```python
lambda numero: numero ** 2
```

Ambas hacen exactamente lo mismo.

---

# ¿Por qué se llama "lambda"?

La palabra:

```python
lambda
```

es una palabra reservada de Python que indica que vamos a crear una función anónima.

El nombre proviene de las matemáticas, concretamente del **cálculo lambda**, una teoría desarrollada por el matemático **Alonzo Church** para describir funciones de forma abstracta. Python adoptó este nombre para representar funciones pequeñas escritas en una sola expresión.

---

# ¿Por qué se llama función anónima?

Una función normal tiene un nombre.

Por ejemplo:

```python
def sumar(a, b):
    return a + b
```

El nombre de la función es:

```python
sumar
```

En cambio, una función lambda normalmente **no tiene nombre**.

Simplemente existe en el lugar donde se necesita.

Por eso también se conoce como **función anónima**.

---

# Sintaxis de una función lambda

La estructura general es:

```python
lambda parámetros: expresión
```

Cada parte tiene un significado.

---

## `lambda`

Indica que estamos creando una función.

---

## Parámetros

Son las variables que recibirán los datos.

Ejemplo:

```python
lambda numero:
```

Aquí:

```python
numero
```

es el parámetro.

---

## `:`

Los dos puntos separan los parámetros de la operación que realizará la función.

---

## Expresión

Después de los dos puntos escribimos la operación que queremos realizar.

Ejemplo:

```python
numero ** 2
```

---

# Ejemplo sencillo

```python
cuadrado = lambda numero: numero ** 2
```

Aquí estamos guardando la función lambda en una variable llamada:

```python
cuadrado
```

Ahora podemos utilizarla como cualquier otra función.

```python
print(cuadrado(6))
```

Resultado:

```
36
```

---

# Comparación

## Función normal

```python
def cuadrado(numero):
    return numero ** 2
```

## Función lambda

```python
cuadrado = lambda numero: numero ** 2
```

Las dos producen exactamente el mismo resultado.

---

# Otro ejemplo

Función normal:

```python
def sumar(a, b):
    return a + b
```

Lambda:

```python
sumar = lambda a, b: a + b
```

Uso:

```python
print(sumar(5, 8))
```

Resultado:

```
13
```

---

# Más de un parámetro

Las funciones lambda pueden recibir varios parámetros.

Ejemplo:

```python
multiplicar = lambda a, b: a * b
```

Uso:

```python
print(multiplicar(4, 6))
```

Resultado:

```
24
```

---

# ¿Puede contener varias líneas?

No.

Una función lambda solo puede contener **una única expresión**.

Por ejemplo, esto es válido:

```python
lambda x: x * 2
```

Pero esto no:

```python
lambda x:
    print(x)
    return x * 2
```

Las funciones lambda no permiten varias instrucciones.

Si necesitas realizar varias operaciones, es mejor utilizar una función definida con `def`.

---

# ¿Qué es una expresión?

Una **expresión** es cualquier parte del código que produce un valor.

Ejemplos:

```python
5 + 3
```

produce:

```python
8
```

---

```python
x * 2
```

produce otro valor dependiendo de `x`.

---

```python
len("Python")
```

produce:

```python
6
```

Las funciones lambda solo pueden contener una expresión.

---

# ¿Es obligatorio usar lambda?

No.

Todo lo que puede hacerse con una función lambda también puede hacerse con una función normal.

De hecho, muchas veces una función normal es más fácil de leer.

---

# ¿Cuándo se utilizan las funciones lambda?

Las funciones lambda suelen utilizarse cuando necesitamos una función pequeña durante un momento concreto.

Son muy comunes con funciones como:

- `sorted()`
- `map()`
- `filter()`
- `reduce()` (del módulo `functools`)

Estas funciones reciben otra función como argumento.

---

# Ejemplo con `sorted()`

Supongamos que tenemos una lista de palabras.

```python
palabras = ["elefante", "sol", "python", "casa"]
```

Queremos ordenarlas según su longitud.

Podemos escribir:

```python
palabras_ordenadas = sorted(palabras, key=lambda palabra: len(palabra))

print(palabras_ordenadas)
```

Resultado:

```python
['sol', 'casa', 'python', 'elefante']
```

---

## ¿Qué significa `sorted()`?

La función:

```python
sorted()
```

ordena los elementos de una colección.

---

## ¿Qué significa `key`?

El parámetro:

```python
key
```

le dice a `sorted()` **qué criterio debe utilizar para ordenar**.

En este ejemplo:

```python
key=lambda palabra: len(palabra)
```

Python calcula la longitud de cada palabra y utiliza ese valor para realizar el ordenamiento.

---

## ¿Qué significa `len()`?

La función:

```python
len()
```

devuelve la cantidad de elementos.

Ejemplo:

```python
len("Python")
```

Resultado:

```python
6
```

---

# Otro ejemplo sencillo

Crear una función que convierta grados Celsius a Fahrenheit.

Función normal:

```python
def convertir(c):
    return c * 9 / 5 + 32
```

Lambda:

```python
convertir = lambda c: c * 9 / 5 + 32
```

Uso:

```python
print(convertir(20))
```

Resultado:

```
68.0
```

---

# Ventajas de las funciones lambda

- Requieren menos código.
- Son útiles para operaciones muy pequeñas.
- Son fáciles de utilizar cuando solo necesitamos una función temporal.
- Se usan con frecuencia junto con `sorted()`, `map()` y `filter()`.

---

# Desventajas

- Pueden ser difíciles de leer si la expresión es complicada.
- Solo permiten una expresión.
- No sustituyen a las funciones normales cuando el código es largo o complejo.

---

# ¿Cuándo usar una función lambda?

Es recomendable usar una función lambda cuando:

- La operación es muy corta.
- Solo se utilizará una vez.
- Queremos escribir menos código.
- La función únicamente devuelve el resultado de una expresión.

Si la función necesita varias instrucciones, comentarios o una lógica más compleja, normalmente es mejor utilizar `def`.

---

# ¿Qué es un paquete pip?

Cuando empiezas a aprender Python, es muy común escuchar frases como:

- "Instala el paquete `numpy`."
- "Usa `pip install pandas`."
- "Necesitas instalar una biblioteca."

Al principio puede parecer confuso porque aparecen varios términos nuevos: **paquete**, **biblioteca**, **módulo** y **pip**.

En este capítulo aprenderás qué significa cada uno de ellos y cómo se relacionan.

---

# Antes de entender qué es `pip`

Primero debemos entender cómo está organizado Python.

Cuando instalas Python en tu ordenador, ya incluye muchas herramientas listas para usar.

Por ejemplo, puedes escribir:

```python
print("Hola")
```

o

```python
import math
```

sin instalar nada adicional.

Pero Python no puede incluir absolutamente todo. Existen miles de herramientas creadas por otros programadores que puedes añadir cuando las necesites.

Aquí es donde entra en juego **pip**.

---

# ¿Qué es un paquete?

Un **paquete** (*package* en inglés) es un conjunto de código escrito por uno o varios programadores para resolver un problema específico.

Puedes imaginar un paquete como una **caja de herramientas**.

Por ejemplo:

- Un carpintero tiene una caja llena de herramientas.
- Un mecánico tiene otra caja diferente.
- Un electricista tiene otra distinta.

Cada caja contiene herramientas especializadas para un trabajo concreto.

En Python ocurre exactamente lo mismo.

Cada paquete contiene funciones, clases y módulos diseñados para realizar determinadas tareas.

---

# ¿Qué significa "código"?

El **código** es el conjunto de instrucciones que escribimos para que un programa haga algo.

Por ejemplo:

```python
print("Hola")
```

es una pequeña pieza de código.

Un paquete puede contener miles o incluso millones de líneas de código.

---

# ¿Qué problemas resuelven los paquetes?

Cada paquete está pensado para una tarea diferente.

Por ejemplo:

- Procesar imágenes.
- Crear gráficos.
- Analizar datos.
- Trabajar con inteligencia artificial.
- Crear videojuegos.
- Conectarse a internet.
- Leer archivos PDF.

En lugar de escribir todo ese código desde cero, podemos instalar un paquete que ya lo hace.

---

# ¿Qué es una biblioteca?

Muchas veces escucharás la palabra **biblioteca** (*library*).

En la práctica, cuando empiezas con Python, **biblioteca** y **paquete** suelen utilizarse casi como sinónimos.

Una biblioteca es una colección de código reutilizable.

Un paquete es una forma de organizar y distribuir ese código.

Por ejemplo:

- NumPy es una biblioteca.
- NumPy también se distribuye como un paquete que instalamos con `pip`.

Por eso muchas personas usan ambas palabras indistintamente.

---

# ¿Qué es un módulo?

Un **módulo** es un único archivo de Python que contiene código.

Por ejemplo:

```
matematicas.py
```

es un módulo.

Dentro puede haber funciones como:

```python
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b
```

---

# ¿Qué es un paquete entonces?

Un paquete normalmente contiene **varios módulos** organizados en carpetas.

Por ejemplo:

```
mi_paquete/
│
├── matematicas.py
├── estadistica.py
├── geometria.py
└── algebra.py
```

Cada archivo es un módulo.

Todos juntos forman un paquete.

---

# ¿Qué es `pip`?

`pip` es el **gestor de paquetes** de Python.

La palabra **gestor** significa que administra o controla algo.

En este caso, `pip` administra los paquetes instalados en Python.

Con `pip` podemos:

- Instalar paquetes.
- Actualizar paquetes.
- Desinstalar paquetes.
- Ver qué paquetes tenemos instalados.

---

# ¿Qué significa `pip`?

Originalmente, `pip` significaba:

> **Pip Installs Packages**

Aunque hoy en día se considera un nombre recursivo (es decir, una definición que contiene el propio nombre), sigue siendo útil pensar en él como una herramienta que **instala paquetes**.

---

# ¿Dónde consigue los paquetes?

Cuando escribimos un comando como:

```bash
pip install numpy
```

`pip` se conecta a un sitio llamado **PyPI**.

---

# ¿Qué es PyPI?

**PyPI** significa:

> **Python Package Index**

Es el repositorio oficial de paquetes de Python.

Puedes imaginarlo como una enorme tienda o biblioteca donde miles de desarrolladores publican sus paquetes para que cualquiera pueda descargarlos.

Actualmente contiene cientos de miles de paquetes.

---

# ¿Cómo funciona `pip`?

Supongamos que escribimos:

```bash
pip install requests
```

Python hace algo parecido a esto:

1. Busca el paquete llamado `requests` en PyPI.
2. Lo descarga desde internet.
3. Lo instala en tu ordenador.
4. Lo deja listo para usar.

Después podrás escribir:

```python
import requests
```

---

# ¿Qué significa `install`?

La palabra:

```bash
install
```

significa:

> **Instalar**

Es decir, copiar el paquete a tu ordenador para poder utilizarlo.

---

# Ejemplo completo

En la terminal escribimos:

```bash
pip install numpy
```

Después, en un programa de Python:

```python
import numpy
```

Ahora ya podemos utilizar todas las herramientas que ofrece NumPy.

---

# ¿Qué significa `import`?

La palabra reservada:

```python
import
```

significa:

> "Quiero utilizar este módulo o paquete en mi programa."

Ejemplo:

```python
import math
```

Ahora podemos usar las funciones del módulo `math`.

Por ejemplo:

```python
import math

print(math.sqrt(25))
```

Resultado:

```
5.0
```

---

# Otro ejemplo

Instalamos el paquete:

```bash
pip install emoji
```

Después:

```python
import emoji

print(emoji.emojize("Python es divertido :smile:"))
```

Resultado:

```
Python es divertido 😄
```

---

# Algunos paquetes muy conocidos

## NumPy

Se utiliza para realizar cálculos matemáticos y trabajar con grandes cantidades de números.

Instalación:

```bash
pip install numpy
```

---

## Pandas

Se utiliza para analizar datos.

Instalación:

```bash
pip install pandas
```

---

## Matplotlib

Permite crear gráficos.

Instalación:

```bash
pip install matplotlib
```

---

## Requests

Permite hacer peticiones a páginas web y APIs.

Instalación:

```bash
pip install requests
```

---

## OpenCV

Se utiliza para trabajar con imágenes y visión artificial.

Instalación:

```bash
pip install opencv-python
```

---

# ¿Cómo saber qué paquetes tengo instalados?

Podemos escribir:

```bash
pip list
```

Resultado (ejemplo):

```
Package        Version
-------------- --------
numpy          2.1.0
pandas         2.3.1
matplotlib     3.10.0
```

---

# ¿Cómo actualizar un paquete?

Escribimos:

```bash
pip install --upgrade numpy
```

`pip` descargará la versión más reciente e instalará la actualización.

---

# ¿Cómo desinstalar un paquete?

Si ya no lo necesitamos:

```bash
pip uninstall numpy
```

`pip` eliminará el paquete del ordenador.

---

# ¿Qué ocurre si un paquete ya está instalado?

Si intentamos instalarlo otra vez:

```bash
pip install numpy
```

`pip` comprobará si ya existe.

Si ya está instalado y actualizado, normalmente mostrará un mensaje indicando que no es necesario volver a instalarlo.

---

# ¿Necesito internet para instalar un paquete?

Sí.

La primera vez que instalas un paquete, `pip` necesita descargarlo desde PyPI, por lo que requiere conexión a internet.

Una vez instalado, normalmente puedes utilizarlo sin conexión.

---

# ¿Todos los programas de Python necesitan `pip`?

No.

Python incluye una **biblioteca estándar** (*Standard Library*) con muchos módulos que ya vienen instalados.

Por ejemplo:

```python
import math
```

```python
import random
```

```python
import os
```

Estos módulos ya forman parte de Python y no es necesario instalarlos con `pip`.

En cambio, paquetes como `numpy`, `pandas` o `requests` deben instalarse previamente porque no vienen incluidos por defecto.

---
