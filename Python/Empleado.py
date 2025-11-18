class Empleado:

    def __init__(self,nombre,appellido,horas,edad):
        self.nombre= nombre
        self.appellido = appellido
        self.horas = horas
        self.edad = edad
        self.Documento_identidad = None

    def agregar_documento(self,documento_identidad):
        self.documento_identidad = documento_identidad
        print("Documento guardado")

    def ejecutar_accion(self):
        print("Haciendo algo")

class Deportista(Empleado):
    def __init__(self,nombre,appellido,horas,edad,deporte):
        super().__init__(nombre,appellido,horas,edad)
        self.deporte = deporte

    def ejecutar_accion(self):
        super().ejecutar_accion()
        print(f"Practicando {self.deporte}")

class Ciclista(Deportista):
    def __init__(self,nombre,apellido,horas,edad):
        self.deporte = "Ciclismo"
        super().__init__(nombre,apellido,horas,edad,self.deporte)

    def pedalear(self):
        print("Pedaleando")

class Persona:

    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad = edad
        self.distancia_recorrida = 0

    def __add__(self,distancia):
        self.distancia_recorrida += distancia
        return self.distancia_recorrida

    def __lt__(self, otra_persona):
        return self.edad < otra_persona.edad

paco = Persona("Paco",27)
emilio = Persona("Emidio",26)

print(paco < emilio)

paco + 15
paco + 45
print(paco.distancia_recorrida)


nairo = Ciclista("Nairo","Quintana",100,33)
nairo.ejecutar_accion()
nairo.agregar_documento(4567)

juliana = Deportista('Juliana','Landaverde',100,26,'Volleyball')
juliana.ejecutar_accion()
print(juliana.deporte)
juliana.ejecutar_accion()



    
paco = Empleado('Francisco','Martinez',100,25
)
print(paco.nombre)
print(paco.edad)
paco.agregar_documento(1234)
paco.ejecutar_accion()


# class AnimalAerreo:
#     def comer(self):
#         print("Animal aereo comiendo")

#     def volar(self):
#         print("Volando")

# class AnimalTerrestre:
#     def comer(self):
#         print("Animal Terrestre comiendo")

#     def caminar(self):
#         print("Caminando")

# class  Pajaro(AnimalAerreo, AnimalTerrestre): #MOR Method Order Resolution
#     pass


# pato = Pajaro()
# pato.volar()
# pato.caminar()
# pato.comer()