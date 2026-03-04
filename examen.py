import random

def registrarse(lista_usuarios):
    print("\n--- REGISTRO DE USUARIO ---")
    correo_usuario = input("Escribe tu correo: ")
    clave_usuario = input("Escribe tu contraseña: ")

    usuario = {"correo": correo_usuario, "clave": clave_usuario}

    lista_usuarios = lista_usuarios + [usuario] 
    print("Usuario guardado correctamente")
    return lista_usuarios


def login(lista_usuarios):
    print("\n--- INICIAR SESIÓN ---")
    intentos = 3

    while intentos > 0:
        correo_usuario = input("Correo: ")
        clave_usuario = input("Contraseña: ")

        posicion = 0
        encontrado = False

        while posicion < len(lista_usuarios):
            usuario_actual = lista_usuarios[posicion]

            if usuario_actual["correo"] == correo_usuario and usuario_actual["clave"] == clave_usuario:
                encontrado = True

            posicion = posicion + 1

        if encontrado:
            print("Login exitoso")
            return True
        else:
            intentos = intentos - 1
            print("Datos incorrectos. Intentos restantes:", intentos)

    print("Cuenta bloqueada")
    return False


def crear_usuarios_servicio():
    lista_servicio = []
    numero = 1

    while numero <= 10:
        consumos = []
        contador = 1

       
        while contador <= 30:
            consumos = consumos + [random.randint(100, 500)]
            contador = contador + 1

        usuario = {
            "id": numero,
            "nombre": "Usuario" + str(numero),
            "documento": 1000 + numero,
            "estrato": random.randint(1, 6),
            "consumos": consumos,
            "estado": "ACTIVO"
        }

        lista_servicio = lista_servicio + [usuario]
        numero = numero + 1

    return lista_servicio


def ordenar_por_consumo(lista_servicio):
  
    posicion = 0
    while posicion < len(lista_servicio):
        siguiente = posicion + 1
        while siguiente < len(lista_servicio):
            total1 = 0
            total2 = 0

           
            contador = 0
            while contador < len(lista_servicio[posicion]["consumos"]):
                total1 = total1 + lista_servicio[posicion]["consumos"][contador]
                contador = contador + 1

            contador = 0
            while contador < len(lista_servicio[siguiente]["consumos"]):
                total2 = total2 + lista_servicio[siguiente]["consumos"][contador]
                contador = contador + 1

           
            if total1 > total2:
                temporal = lista_servicio[posicion]
                lista_servicio[posicion] = lista_servicio[siguiente]
                lista_servicio[siguiente] = temporal

            siguiente = siguiente + 1
        posicion = posicion + 1

   
    print("\nUsuarios ordenados por consumo total:")
    posicion = 0
    while posicion < len(lista_servicio):
        total = 0
        contador = 0
        while contador < len(lista_servicio[posicion]["consumos"]):
            total = total + lista_servicio[posicion]["consumos"][contador]
            contador = contador + 1
        print(lista_servicio[posicion]["nombre"], "Total consumo:", total)
        posicion = posicion + 1


def menu():
    usuarios = []  
    usuarios_servicio = crear_usuarios_servicio() 

    opcion = 0
    while opcion != 4:
        print("\n--- MENU ---")
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Ordenar usuarios por consumo")
        print("4. Salir")

        opcion = int(input("Escribe tu opción: "))

        if opcion == 1:
            usuarios = registrarse(usuarios)

        if opcion == 2:
            login(usuarios)

        if opcion == 3:
            ordenar_por_consumo(usuarios_servicio)

        if opcion == 4:
            print("Programa terminado")


menu()