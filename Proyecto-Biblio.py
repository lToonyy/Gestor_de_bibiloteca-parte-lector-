class biblioteca:
    def __init__ (self,list,nombre):
        self.list=list
        self.nombre=nombre
        self.lp={"laura":"Locuras"}
        
    def mostrar_libros(self):
        print("Hola, aca le mostramos los libros que hay en la biblioteca")
        print(self.list)

    def añadir(self,libro):
        self.list.append(libro)

    def prestar(self,librodata,nombredata):
        print("Ha elegido pedir prestado un libro")
        if librodata in self.list:
            self.list.remove(librodata)
            self.lp[nombredata] = librodata   
            print(f"El libro {librodata} fue correctamente prestado a {nombredata}")
        else:
            print("En estos momentos no esta disponible ese libro, si quiere saber que libros se encuentran disponibles seleccione la opcion 1")

    def devolver(self,librodata,nombredata):
        if librodata in self.list:
            self.list.append(librodata)
            del self.lp[librodata]      
            print(f"El libro {librodata} fue correctamente devuelto por {nombredata}")   
        else:
            print("El libro no aparece en la lista de libros prestados, si quiere agregar libros a nuestra biblioteca seleccione la opcion 2")

def menu():
    continuar=True
    while continuar: 
        print("Bienvenido a la libreria Ortiz, estas son las opciones:")
        opciones="""
        1.¿Que libros se encuentran disponibles?
        2.Añadir libro
        3.Pedir prestado un libro
        4.Devolver libro
        5.Salir
        """
        print(opciones)
        
        d=input("Que quiere hacer?:")
        if d== "1":
            biblioteca_ortiz.mostrar_libros()

        elif d=="2":
            libro=input("Hola, que libro desea añadir?:")
            biblioteca_ortiz.añadir(libro)  

        elif d=="3":
            librodata= input("Hola, que libro quiere pedir prestado?:")
            nombredata=input("Cual es su fakin nombre?:")
            biblioteca_ortiz.prestar(librodata,nombredata)

        elif d=="4":
            librodata=input("Hola, que libro quiere devolver?:")
            nombredata=input("Hola, cual es su nombre?:")
            biblioteca_ortiz.devolver(librodata,nombredata)

        elif d=="5":
            break
        else:
            print("Seleccione una opcion correcta")    


nombre="Tony"
list=["Luna de Puton"]
biblioteca_ortiz=biblioteca(list,nombre)
menu()
