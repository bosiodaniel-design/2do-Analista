class Estudiante:
    def __init__(self, Nombre, Edad, Grado, Calidad ):
        self.nom = Nombre
        self.edad = Edad
        self.grado = Grado
        self.cal = Calidad
    def estudiar(self):
        print(f"el estudiante {self.nom} esta estudiando ")
        print(f"el setudiante es : {self.cal}")
    def correr(self):
        print("esta corrriendo en la calle")


alumno1 = Estudiante("Carlos", "25", "2do" , "malo")
perro = Estudiante("Thor", "2","1", "exelente")

#print(perro.correr())
#perro.correr()
#alumno1.correr()


#print(f"el estudiante es : {perro.cal}")
#print(perro.nom)
#print(perro.grado)
#print(perro.estudiar())

#print(estudiante2.estudiar())    