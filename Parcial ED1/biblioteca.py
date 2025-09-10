import os
import csv

USUARIOS_FILE = 'usuarios.csv'
PRESTAMOS_FILE = 'prestamos.csv'
LIBROS_FILE = 'libros.csv'

def truncate_file(file_name):
    """
    Truncates (empties) the file content, leaving it blank.
    """
    with open(file_name, 'w') as file:
        # The file is automatically emptied when opened in 'w' mode.
        pass

# Function to add transaction records to the sequential file
def agregar_libro(file_name, libros):
    """
    Adds a new transaction to the file sequentially.
    """
    with open(file_name, 'a') as file:  # 'a' is for append mode
        file.write(f"{libros['ID']},{libros['titulo']},{libros['autor']},{libros['categoria']},{libros['anio']},{libros['stock']}\n")


# Function to read all transactions in sequential order
def read_libros(file_name):
    
    libros = []
    try:
        with open(file_name, 'r') as file:
            for line in file:
                # Split each line by commas to extract the fields
                id, titulo, autor, categoria, anio, stock  = line.strip().split(',')
                libros.append({
                    'ID': Id,
                    'titulo': titulo,
                    'autor': autor,
                    'categoria': categoria,
                    'anio': anio,
                    'stock': stock
                })
    except FileNotFoundError:
        print("Debes escoger tu libro primero")
    return libros

def cargar_usuarios():
    
    usuarios = []
    if os.path.exists(USUARIOS_FILE):
        with open(USUARIOS_FILE, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['id'] = int(row['id'])
                usuarios.append(row)
    return usuarios


def guardar_usuarios(usuarios):

    with open(USUARIOS_FILE, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ['id', 'nombre', 'email']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for c in usuarios:
            writer.writerow(c)
def nuevo_usuario(usuarios):
    
    nombre = input('Nombre: ').strip()
    email = input('Email: ').strip()
    new_id = obtener_new_id(usuarios, 'id')
    usuarios.append({'id': new_id, 'nombre': nombre, 'email': email,
                     })
    guardar_usuarios(usuarios)
    print("Usuario agregado con ID:", new_id)

def menu():
    usuarios = cargar_usuarios()
    while True:
        print("\nMENÚ PRINCIPAL")
        print("1.Agregar nuevo usuario ")
        print("2.Ver libros por el año")
        print("3. Total préstamo por libro ")
        print("4. Usuarios que han realizado préstamos")
        print("5. Salir de la biblioteca")

        opcion = input("Opción: ").strip()

        if opcion == '1':
           nuevo_usuario(usuarios)
        elif opcion == '2':
            read_libros
        elif opcion == '5':
            print("Saliendo...")
            
        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()

