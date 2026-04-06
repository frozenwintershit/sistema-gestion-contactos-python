class Contacto:
    def __init__(self, nombre, telefono, correo, direccion):
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__direccion = direccion

    #obtener informacion
    def get_nombre(self):
        return self.__nombre

    def get_telefono(self):
        return self.__telefono

    def get_correo(self):
        return self.__correo

    def get_direccion(self):
        return self.__direccion

    #introducir informacion
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_telefono(self, telefono):
        self.__telefono = telefono

    def set_correo(self, correo):
        self.__correo = correo

    def set_direccion(self, direccion):
        self.__direccion = direccion

    # diccionario
    def to_dict(self):
        return {
            "nombre": self.__nombre,
            "telefono": self.__telefono,
            "correo": self.__correo,
            "direccion": self.__direccion
        }


class Agenda:
    def __init__(self):
        self.contactos = []  # los contactos son  diccionarios

    # agregar contacto
    def agregar_contacto(self, contacto):
        self.contactos.append(contacto.to_dict())
        print("contacto registrado correctamente.")

    # Mostrar contactos
    def mostrar_contactos(self):
        if not self.contactos:
            print("\nNo hay contactos registrados.\n")
            return

        print("\n" + "="*40)

        for i, c in enumerate(self.contactos, 1):
            print(f"\n📇 Contacto #{i}")
            print("-"*40)

            for clave, valor in c.items():
                print(f"{clave.capitalize()}: {valor}")

            print("-"*40)  #separación entre contactos

        print("="*40 + "\n")

    # buscar por nombre/numero
    def buscar_contacto(self, criterio):
        resultados = [
            c for c in self.contactos
            if criterio.lower() in c["nombre"].lower()
            or criterio in c["telefono"]
        ]
    
        if resultados:
            print("\n" + "=" * 40)
            print("Resultados encontrados")
            print("=" * 40)
    
            for i, c in enumerate(resultados, 1):
                print(f"\nContacto #{i}")
                print("-" * 40)
    
                for clave, valor in c.items():
                    print(f"{clave.capitalize()}: {valor}")
    
                print("-" * 40)
    
            print("=" * 40 + "\n")
    
        else:
            print("\nNo se encontró ningún contacto.\n")

    # editar contacto
    def editar_contacto(self, indice, nombre, telefono, correo, direccion):
        if 0 <= indice < len(self.contactos):
            self.contactos[indice] = {
                "nombre": nombre,
                "telefono": telefono,
                "correo": correo,
                "direccion": direccion
            }
            print("\nContacto actualizado correctamente.\n")
        else:
            print("\nÍndice inválido.\n")

    # eliminar contacto
    def eliminar_contacto(self, indice):
        if 0 <= indice < len(self.contactos):
            eliminado = self.contactos.pop(indice)
            print(f"\nContacto {eliminado['nombre']} eliminado correctamente.\n")
        else:
            print("\nÍndice inválido.\n")


# menú de contactos

def menu():
    agenda = Agenda()

    while True:
        print(r"""
╔══════════════════════════════════╗
║📒 MIS CONTACTOS                  ║
╠══════════════════════════════════╣
║ 1. Agregar contacto              ║
║ 2. Mostrar contactos             ║
║ 3. Buscar contacto               ║
║ 4. Editar contacto               ║
║ 5. Eliminar contacto             ║
║ 6. Salir                         ║
╚══════════════════════════════════╝
""")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            telefono = input("Teléfono: ")
            correo = input("Correo: ")
            direccion = input("Dirección: ")

            contacto = Contacto(nombre, telefono, correo, direccion)
            agenda.agregar_contacto(contacto)

        elif opcion == "2":
            agenda.mostrar_contactos()

        elif opcion == "3":
            criterio = input("Ingrese nombre o teléfono a buscar: ")
            agenda.buscar_contacto(criterio)

        elif opcion == "4":
            agenda.mostrar_contactos()
            try:
                indice = int(input("Número del contacto a editar: ")) - 1
                nombre = input("Nuevo nombre: ")
                telefono = input("Nuevo teléfono: ")
                correo = input("Nuevo correo: ")
                direccion = input("Nueva dirección: ")
                agenda.editar_contacto(indice, nombre, telefono, correo, direccion)
            except ValueError:
                print("\nEntrada inválida\n")

        elif opcion == "5":
            agenda.mostrar_contactos()
            try:
                indice = int(input("Número del contacto a eliminar: ")) - 1
                agenda.eliminar_contacto(indice)
            except ValueError:
                print("\nEntrada inválida\n")

        elif opcion == "6":
            print("\nSaliendo del programa...\n")
            break

        else:
            print("\nOpción inválida\n")


# =========================
# Pruebas básicas
# =========================

def pruebas():
    print("\n=== EJECUTANDO PRUEBAS ===")

    agenda = Agenda()

    # Registro
    c1 = Contacto("mago electrico", "66699969", "magoelectrico@mail.com", "calle magica 666")
    agenda.agregar_contacto(c1)

    # Búsqueda
    agenda.buscar_contacto("mago electrico")
    agenda.buscar_contacto("666")

    print("Pruebas completadas.\n")


if __name__ == "__main__":
    pruebas()   # Ejecuta pruebas
    menu()      # Inicia sistema interactivo
