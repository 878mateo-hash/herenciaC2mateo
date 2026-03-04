class Persona(object):
    def __init__(self):
        self.nombre = ""
        self.apedillos =""
        
    def leerDatosPersona(self):
        self.nombre = input ("Nombre:")
        self.apedillos = input ("Apellidos:")
        
    def mostrarDatosPersona(self):
        print(self.nombre, self.apedillos)