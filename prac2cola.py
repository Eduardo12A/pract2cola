# Clase Order (pedido)
class Order:
    def __init__(self, qtty, customer):
        self.customer = customer
        self.qtty = qtty

    def print(self):
        print("     Customer:", self.customer)
        print("     Quantity:", self.qtty)
        print("     ------------")

    def getQtty(self):
        return self.qtty

    def getCustomer(self):
        return self.customer


# Nodo de la lista enlazada
class Node:
    def __init__(self, info):
        self.info = info
        self.next = None


# Cola basada en lista enlazada
class LinkedQueue:

    def __init__(self):
        self.top = None
        self.tail = None
        self.count = 0

    # número de elementos
    def size(self):
        return self.count

    # verificar si está vacía
    def isEmpty(self):
        return self.count == 0

    # ver primer elemento sin eliminar
    def front(self):
        if self.isEmpty():
            return None
        return self.top.info

    # insertar elemento
    def enqueue(self, info):
        new_node = Node(info)

        if self.isEmpty():
            self.top = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.count += 1

    # eliminar elemento
    def dequeue(self):
        if self.isEmpty():
            return None

        removed = self.top.info
        self.top = self.top.next

        if self.top is None:
            self.tail = None

        self.count -= 1
        return removed

    # imprimir información de la cola
    def printInfo(self):
        print("\n********* QUEUE DUMP *********")
        print("Size:", self.size())

        node = self.top
        i = 1

        while node is not None:
            print("  ** Element", i)
            node.info.print()
            node = node.next
            i += 1

        print("******************************")

    # obtener el elemento n sin eliminarlo
    def getNth(self, pos):

        if pos <= 0 or pos > self.size():
            return None

        node = self.top
        i = 1

        while node is not None:
            if i == pos:
                return node.info
            node = node.next
            i += 1

        return None


# --- BLOQUE DE INTERACCIÓN CON EL USUARIO ---
if __name__ == "__main__":
    queue = LinkedQueue()

    while True:
        print("\n--- SISTEMA DE GESTIÓN DE PEDIDOS (COLA) ---")
        print("1. Agregar pedido (Enqueue)")
        print("2. Atender/Eliminar pedido (Dequeue)")
        print("3. Ver primer pedido (Front)")
        print("4. Ver n-ésimo pedido (getNth)")
        print("5. Mostrar todos los pedidos (PrintInfo)")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cliente = input("Nombre del cliente: ")
            cantidad = int(input("Cantidad solicitada: "))
            nuevo_pedido = Order(cantidad, cliente)
            queue.enqueue(nuevo_pedido)
            print(f"¡Pedido de {cliente} agregado con éxito!")

        elif opcion == "2":
            eliminado = queue.dequeue()
            if eliminado:
                print("Atendiendo pedido de:")
                eliminado.print()
            else:
                print("La cola está vacía, no hay nada que eliminar.")

        elif opcion == "3":
            primero = queue.front()
            if primero:
                print("El siguiente en la fila es:")
                primero.print()
            else:
                print("La cola está vacía.")

        elif opcion == "4":
            pos = int(input("Ingrese la posición que desea consultar: "))
            pedido_n = queue.getNth(pos)
            if pedido_n:
                print(f"Pedido en la posición {pos}:")
                pedido_n.print()
            else:
                print("Posición no válida.")

        elif opcion == "5":
            queue.printInfo()

        elif opcion == "6":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida, intente de nuevo.")