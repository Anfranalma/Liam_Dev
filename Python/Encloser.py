def saludar():
    mensaje = "Buen dia"

    def imprimir_saludo():
        print(mensaje)

    return imprimir_saludo

saludo_maje = saludar()
saludo_maje()

def agregar_persona():
    directorio = {}
    def agregar(nombre,edad,ciudad):
        directorio[nombre] = {"edad": edad, "ciudad": ciudad}
        return directorio
    return agregar

jose = agregar_persona()
directorio = jose("Jose",27,"San Salvador")
directorio = jose("Felipe",35,"San Vicente")
directorio = jose("Emiliano",24,"San Jose De Ocoa")
print(directorio)

def funcion_decoradora(funcion):
    def funcion_envolvente():
        print("Dentreo de la funcion envolvente")
        funcion()

    return funcion_envolvente

# def funcion_prueba():
#     print("Funcion de prueba")

# funcion_prueba = funcion_decoradora(funcion_prueba)
# funcion_prueba()

@funcion_decoradora
def funcion_prueba():
    print("Funcion de prueba")

funcion_prueba()




