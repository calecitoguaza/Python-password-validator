Validador de Llave de Acceso (Passkey Validator)
Este script de Python implementa un sistema simple y continuo de validación de credenciales por consola.

Descripción
El programa solicita de forma repetida una clave numérica al usuario hasta que este introduce el código correcto (8244). 
Cuenta con manejo de errores básico para evitar que la aplicación falle si se introducen letras o caracteres especiales.

Código Fuente
passkey = None
while True:
    try:
        passkey = int(input("Enter the passkey: "))
        if passkey == 8244:
            print("Access granted.")
            break # Detiene el bucle inmediatamente al acertar
        else:
            print("Incorrect passkey, try again.")
    except ValueError:
        print("Invalid input. Please enter numbers only.")
