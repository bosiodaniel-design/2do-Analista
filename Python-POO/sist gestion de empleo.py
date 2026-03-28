

class Empleado:#Clase Madre

    def __init__(self,Nombre, Cargo, Salario, Antiguedad, Valor_Hora,Horas_trabajadas):#Atributos
        self.Nombre = Nombre
        self.Cargo = Cargo
        self.Salario = Salario
        self.Antiguedad = Antiguedad
        self.Valor_Hora = Valor_Hora
        self.Horas_trabajadas = Horas_trabajadas

    def nom_y_salariobase(self):
        print(f"El nombre del trabajador es : {self.Nombre} y su salario base es de : {self.Salario}")
        
         
    def calcular_sueldo(self):
          print(f"El sueldo total base es : {self.Salario} mas {self.Valor_Hora*self.Horas_trabajadas}")
          print(f"El calculo del sueldo completo es : {self.Salario+(self.Valor_Hora*self.Horas_trabajadas)}" )
                     
class Empleado_Contratado(Empleado):
    def __init__(self,Nombre, valor_hora, horas_trabajadas):
        super().__init__(Nombre,horas_trabajadas, valor_hora)
        
        
    def calcular_sueldo(self):
          print(f"el sueldo a cobrarn es :{self.Valor_Hora*self.Horas_trabajadas}")

    def actualizar_datos(self):
         
        Horas_trabajadas = 

class Empleado_Fijo(Empleado):
    def __init__(self,Nombre, Cargo, Salario, Antiguedad, Valor_Hora,Horas_trabajadas ):
          super().__init__(Nombre, Cargo, Salario, Antiguedad, Valor_Hora,Horas_trabajadas)
          
    def calcular_bono(self):
          
          print(f"El Bono antiguedad mas el basico da un total de :{self.Salario + 100000} ")
   
          

    
     
          
   
   
        
         
 

trabajador1 = Empleado("Carlos", "Operario",900000,"5 years",450,25,) 
#trabajador1 = Empleado_Fijo("Carlos", "Operario", 900000, "5 years",450,25)

trabajador2 = Empleado_Fijo("Aldana", "Gerente", 2500000 , "20 years",1000)     
trabajador3 = Empleado_Contratado("Juan", "Seguridad", 1000000 , "5 years",600)

trabajador1.nom_y_salariobase()
trabajador1.calcular_sueldo()
trabajador1.calcular_bono()



#print(f"el nombre es: {trabajador1.Nombre} y su sueldo basico es {trabajador1.Salario}")

#print(f"El sueldo total es: {trabajador1.valor_hora*trabajador1.horas_trabajadas}")   



