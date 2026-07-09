from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def mostrar_menu():
    print("\n" + "=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("-" * 40)
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("-" * 40)
    print("7. Salir")
    print("=" * 40)

def ejecutar():
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                print("\n--- Registrar Producto ---")
                nombre = input("Ingrese nombre: ")
                categoria = input("Ingrese categoría: ")
                precio = float(input("Ingrese precio: "))
                disp = input("¿Disponible? (s/n): ").strip().lower()
                disponible = disp == "s"

                nuevo_producto = Producto(nombre, categoria, precio, disponible)
                if restaurante.registrar_producto(nuevo_producto):
                    print("Producto registrado correctamente")
                else:
                    print("Ya existe un producto con ese nombre")

            elif opcion == "2":
                print("\n-- Lista de Productos --")
                productos = restaurante.listar_productos()
                if productos:
                    for prod in productos:
                        print(prod.mostrar_informacion())
                else:
                    print("No hay productos registrados")

            elif opcion == "3":
                print("\n-- Buscar Producto --")
                texto = input("Ingrese nombre o parte del nombre: ")
                encontrados = restaurante.buscar_producto(texto)
                if encontrados:
                    print(f"Se encontraron {len(encontrados)} resultado(s):")
                    for p in encontrados:
                        print(p.mostrar_informacion())
                else:
                    print("No se encontraron coincidencias")

            elif opcion == "4":
                print("\n-- Registrar Cliente --")
                nombre = input("Ingrese nombre completo: ")
                correo = input("Ingrese correo electrónico: ")
                id_cli = int(input("Ingrese ID único: "))

                nuevo_cliente = Cliente(nombre, correo, id_cli)
                if restaurante.registrar_cliente(nuevo_cliente):
                    print("Cliente registrado correctamente")
                else:
                    print("Ya existe un cliente con ese ID")

            elif opcion == "5":
                print("\n-- Lista de Clientes --")
                clientes = restaurante.listar_clientes()
                if clientes:
                    for cli in clientes:
                        print(cli)
                else:
                    print("No hay clientes registrados")

            elif opcion == "6":
                print("\n-- Buscar Cliente --")
                criterio = input("Ingrese nombre o correo: ")
                encontrados = restaurante.buscar_cliente(criterio)
                if encontrados:
                    print(f"Se encontraron {len(encontrados)} resultado(s):")
                    for c in encontrados:
                        print(c)
                else:
                    print("No se encontraron coincidencias")

            elif opcion == "7":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción inválida, intente nuevamente")

        except ValueError as e:
            print(f"Error en los datos: {e}")

if __name__ == "__main__":
    ejecutar()