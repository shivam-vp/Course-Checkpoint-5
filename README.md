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



