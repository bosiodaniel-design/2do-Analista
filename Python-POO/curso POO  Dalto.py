class Celular:#cree la clase celular
    def __init__(self, maraca, modelo, camara):#cree atributos\propiedades
        self.marc = maraca
        self.mode = modelo
        self.cam = camara

    def llamar(self):#funciones que hace
        print(f"estas llamando a Naty desde tu: {self.marc}")   
    
    def cortar(self):#funciones que hace
        print(f"cortaste la llamada desde tu: {self.mode}")  

    def rediscar(self):#funciones que hace
        print("repetir llamada")
    
    def foto(self):#funciones que hace
        print(f"tomaste una foto con tu camara de: {self.cam}")   




celular1 = Celular("iphone", "16pro", "48mp")#crea objetos
celular2 = Celular("wawey", "X23", "35mp")#crea objetos
celular3 = Celular("motorola","edge60", "50mp")#crea objetos

#print(celular2.llamar())

print(celular2.foto())


#celular2.camara = "48mpx"




#print(celular3.marc)
#rint(celular1.marca)