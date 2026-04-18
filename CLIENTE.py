class Cliente:
    def __init__(self, nombre, apellido, genero, ocupacion):
        self._nombre = nombre
        self._apellido = apellido
        self._genero = genero
        self._ocupacion = ocupacion

    # metodo para permitir conocer o ver el atributo del nombre
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    #  metodo para permitir conocer o ver el atributo del apellido
    @property
    def apellido(self):
        return self._apellido

    @apellido.setter
    def apellido(self, nuevo_apellido):
        self._apellido = nuevo_apellido

    #  metodo para permitir conocer o ver el atributo del genero
    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, nuevo_genero):
        self._genero = nuevo_genero

    # metodo para permitir conocer o ver el atributo de ocupacion
    @property
    def ocupacion(self):
        return self._ocupacion

    @ocupacion.setter
    def ocupacion(self, nueva_ocupacion):
        self._ocupacion = nueva_ocupacion

    # metodo para mostrar datos
    def __str__(self):
        return f"Cliente: {self._nombre} {self._apellido}, Género: {self._genero}, Ocupación: {self._ocupacion}"

if __name__ == "__main__":
    cliente1 = Cliente("Maria", "Paz", "Femenino", "Ingeniera")

    print(cliente1)

    # Modificando datos (encapsulación)
    cliente1.nombre = "Ana"
    cliente1.ocupacion = "Doctora"

    print(cliente1)