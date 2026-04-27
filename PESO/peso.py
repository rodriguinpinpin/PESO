# App para verificar peso según género

def main():
    # Pedir género
    genero = input("¿Cuál es tu género? (femenino/masculino): ").lower().strip()
    
    # Pedir peso
    try:
        peso = float(input("¿Cuál es tu peso en kg?: "))
    except ValueError:
        print("Por favor, ingresa un número válido para el peso.")
        return
    
    # Verificar condición
    if genero == "femenino" and peso > 70:
        print("¡Alerta de gorda!")
    else:
        print(f"Tu peso es {peso} kg y eres {genero}.")

if __name__ == "__main__":
    main()