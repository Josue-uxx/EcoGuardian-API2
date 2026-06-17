from assistant.chatbot import ask
from assistant.ecoscore import calculate_score

while True:

    print("\n===== EcoGuardian AI =====")
    print("1. Chat ecológico")
    print("2. Ver EcoScore")
    print("3. Salir")

    opcion = input("\nSeleccione una opción: ")

    # CHAT
    if opcion == "1":

        while True:

            pregunta = input(
                "\nPregunta (escribe 'volver' para regresar): "
            )

            if pregunta.lower() == "volver":
                break

            respuesta = ask(pregunta)

            print("\n" + respuesta)

    # ECOSCORE
    elif opcion == "2":

        stats = calculate_score()

        print("\n===== EcoScore =====")
        print(f"Objetos detectados: {stats['total']}")
        print(f"Reciclables: {stats['recyclables']}")
        print(f"Compostables: {stats['compostables']}")
        print(f"Puntaje ecológico: {stats['score']}")

    # SALIR
    elif opcion == "3":

        print("\nGracias por usar EcoGuardian AI.")
        break

    else:

        print("\nOpción inválida.")