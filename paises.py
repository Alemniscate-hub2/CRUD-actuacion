paises = {
    "Brasil": "Brasilia",
    "México": "Ciudad de México",
    "Argentina": "Buenos Aires",
    "Colombia": "Bogotá",
    "Chile": "Santiago",
    "Perú": "Lima",
    "Ecuador": "Quito",
    "República Dominicana": "Santo Domingo",
    "Guatemala": "Ciudad de Guatemala",
    "Panamá": "Ciudad de Panamá"
}

# 2
print("\n\n\n")
print("2")
print(paises["Ecuador"])

# 3
print("\n\n\n")
print("3")
paises["venezuela"]="caracas"
print(paises)

# 4
print("\n\n\n")
print("4")
paises["Ecuador"]="guayaquil"
print(paises)

# 5
print("\n\n\n")
print("5")
paises.pop("Chile")
print(paises)

# 6
print("\n\n\n")
print("6")
paises.popitem()
print(paises)

# 7
print("\n\n\n")
print("7")
lista = ["venezuela", "colombia", "ecuador", "peru"]
diccionario = {lista[0]: "caracas", lista[1]: "bogota", lista[2]: "quito", lista[3]: "lima"}
print(diccionario)

# 8
print("\n\n\n")
print("8")
for k in paises.keys():
    print(k)

# 9a
print("\n\n\n")
print("9a")
for v in paises.values():
    print(v)

# 9b
print("\n\n\n")
print("9b")
jugadores={"nombre":"Alejandro", "apellido":"Freire", "edad":18, "partidos jugados":4, "partidos ganados":3}
print(jugadores)

# 10
print("\n\n\n")
print("10")
jugadores["detalleanios"] = [2020, 2022, 2024]
print(jugadores)

# 11
print("\n\n\n")
print("11")
detalleanios = {"temporadas": [2020, 2021, 2022, 2023, 2024]}
jugadores1 = {"nombre": "Alejandro", "apellido": "Freire", "edad": 18, "partidos jugados": 4, "partidos ganados": 3}
jugadores1["detallesanios"] = detalleanios["temporadas"]
print(jugadores1)

# 12
print("\n\n\n")
print("12")
for k in jugadores1.keys():
    print(k)

# 13
print("\n\n\n")
print("13")
for v in jugadores1.values():
    print(v)

# 14
print("\n\n\n")
print("14")
print(len(jugadores1))

# 15
print("\n\n\n")
print("15")
for i in jugadores.items():
    print(i)

# 16
print("\n\n\n")
print("16")
monedas = {"Euro":"€", "Dolar":"$", "Yen":"¥"}
moneda = input("Ingresa una divisa: ").title()
if moneda in monedas:
    print(monedas[moneda])
else:
    print("La divisa no se encuentra")

# 17
print("\n\n\n")
print("17")
nombre = input("¿Cómo te llamas? ")
edad = input("¿Cuántos años tienes? ")
direccion = input("¿Cuál es tu dirección? ")
telefono = input("¿Cuál es tu número de teléfono? ")
usuario = {"nombre": nombre, "edad": edad, "direccion": direccion, "telefono": telefono}
print(f"{usuario['nombre']} tiene {usuario['edad']} años, vive en {usuario['direccion']} y su número de teléfono es {usuario['telefono']}.")