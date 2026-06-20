passkey = None  

while True:
    try:
        passkey = int(input("Enter the passkey: "))
        
        if passkey == 8244:
            print("Access granted.")
            break  # Detiene el bucle inmediatamente al acertar
        else:
            print("Incorrect passkey, try again.")
            
    except ValueError:
        print("Invalid input. Please enter numbers only.")
