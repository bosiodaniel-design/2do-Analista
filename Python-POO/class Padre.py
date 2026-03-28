class Padre():
    def reir(self):
        print("risa contagiosa")

class Madre():
    def vocacion(self):
        print("abogada")

class Hija(Padre, Madre):
    pass

hija = Hija()

hija.reir()
hija.vocacion()



    
    