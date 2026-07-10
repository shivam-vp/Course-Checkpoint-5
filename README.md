# Respuestas sobre conceptos básicos de Python

## 1. ¿Qué es un condicional?

Un **condicional** es una estructura de control que permite al programa tomar decisiones. Le dice al código: **"Si se cumple esta condición, haz esto; si no se cumple, haz aquello"**. Es el equivalente a las decisiones que tomas en la vida real (por ejemplo: *si está lloviendo, llevo paraguas*).

Se utiliza para controlar el flujo de ejecución de un programa, permitiendo que sea dinámico y responda a diferentes datos o situaciones. Python utiliza las palabras clave `if`, `elif` (*else if*) y `else`.

### Ejemplo

```python
age = 18

if age >= 18:
    print("Eres mayor de edad. ¡Puedes entrar al sistema!")
elif age > 13:
    print("Eres un adolescente. Acceso restringido.")
else:
    print("Eres menor de edad. Acceso denegado.")
```

Si la persona tiene **18 años o más**, se le permitirá acceder al sistema. De lo contrario, el programa verificará si es **mayor de 13 años** mediante la instrucción `elif`; si es así, se le otorgará acceso restringido. Si no se cumple ninguna de estas condiciones, el programa denegará totalmente el acceso al sistema.

Al incorporar la instrucción `else`, nos aseguramos de contemplar todas las posibilidades.

---

## 2. ¿Cuáles son los diferentes tipos de bucles en Python? ¿Por qué son útiles?

Un **bucle** (*loop*) es una estructura que repite un bloque de código mientras se cumpla una condición (`while`) o se recorra una colección de elementos (`for`).

Son útiles porque evitan la repetición innecesaria de código. Si necesitas procesar **1.000 usuarios**, por ejemplo, no escribes el mismo código 1.000 veces: utilizas un bucle.

### Bucle `for`

El bucle `for` se usa cuando sabes de antemano cuántas veces quieres repetir una acción.

#### Ejemplo

```python
cars = ["BMW", "Volkswagen", "Porsche"]

for car in cars:
    print(car)
```

Aquí tenemos una lista de automóviles y hemos logrado que nuestro programa muestre el nombre de cada uno sin tener que repetir el mismo código para cada vehículo. Con solo dos líneas podemos obtener la misma funcionalidad incluso con listas mucho más extensas, ahorrando así tiempo y espacio.

### Bucle `while`

El bucle `while` se ejecuta un número indeterminado de veces, mientras una condición sea verdadera (`True`).

#### Ejemplo

```python
intentos = 3

while intentos > 0:
    print("Intentos restantes", intentos)
    intentos -= 1  # Importante para evitar un bucle infinito
```

Aquí tenemos un programa sencillo que cuenta con un número fijo de intentos y muestra cuántos quedan, disminuyendo esa cifra en una unidad tras cada ejecución del bucle.

Sin la condición de que los intentos sean mayores que cero, se produciría un **bucle infinito**, ya que el programa seguiría ejecutándose indefinidamente.

---

## 3. ¿Qué es una lista por comprensión en Python?

Las **listas por comprensión** (*list comprehensions*) son una forma concisa y elegante de crear listas nuevas aplicando una expresión a cada elemento de una secuencia existente.

Por ejemplo, imagina que tienes una caja con números (tu lista original) y quieres crear otra caja con los cuadrados de esos números.

El método tradicional sería:

```python
numeros = [1, 2, 3]
resultado = []

for n in numeros:
    resultado.append(n ** 2)
```

Aquí hemos creado una caja vacía. Tomamos cada número de la caja original uno por uno, lo elevamos al cuadrado y, por último, metemos el resultado en la caja nueva.

Con listas por comprensión, se puede hacer todo esto de una forma mucho más rápida y sencilla:

```python
numeros = [1, 2, 3]
resultado = [n ** 2 for n in numeros]
```

Aquí obtenemos el mismo resultado (`[1, 4, 9]`) utilizando una lista por comprensión.

---

## 4. ¿Qué es un argumento en Python?

En Python, los **argumentos** son los valores reales que se pasan a una función cuando esta es llamada. Son el puente de información entre el código que llama a la función y el código que se ejecuta dentro de ella.

La función define **parámetros** (variables internas) y, al llamarla, enviamos los **argumentos**.

### Ejemplo

```python
def saludar(nombre):
    print("Hola,", nombre)

# "Ana" es el argumento que enviamos
saludar("Ana")
```

Aquí tenemos una función llamada `saludar` con un parámetro llamado `nombre`, que es una variable local de la función.

El nombre concreto que introducimos al llamar a la función, en este caso `"Ana"`, es el **argumento** que le pasamos.

---

## 5. ¿Qué es una función Lambda en Python?

Una **función Lambda** es una pequeña función anónima (sin nombre) que puede tener cualquier número de argumentos, pero solo una expresión.

Se utilizan cuando necesitas una función rápida durante un corto período de tiempo.

Por ejemplo, si queremos crear una función que multiplique dos números, podríamos escribir:

```python
def multiplicar(a, b):
    return a * b

print(multiplicar(5, 2))
```

Con una función Lambda, podemos crear la misma funcionalidad de una forma más compacta:

```python
multiplicar_lambda = lambda a, b: a * b

print(multiplicar_lambda(5, 2))
```

Después de escribir `lambda`, incluimos los argumentos (`a` y `b`) y, tras los dos puntos, escribimos la expresión que queremos ejecutar. En este caso, multiplicamos ambos argumentos y devolvemos el resultado.

---

## 6. ¿Qué es un paquete `pip`?

`pip` es el instalador de paquetes estándar para Python.

Permite instalar, gestionar y desinstalar bibliotecas (paquetes) que no forman parte de la biblioteca estándar de Python, pero que son esenciales para el desarrollo profesional.

Se utiliza desde la terminal o línea de comandos.

Podemos instalar paquetes utilizando la sintaxis:

```bash
pip install nombre_del_paquete
```

Y podemos ver los paquetes instalados con:

```bash
pip list
```
