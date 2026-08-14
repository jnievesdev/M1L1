meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "AURA" : "Nivel de epicidad",
            }
while True: 
    print('--------MENU--------')
    print("1. Buscar Palabra")
    print("2. Agregar Palabra")
    print("3. Salir")
    option = int(input("Ingrese la opcion: "))
    
    if option == 1: 
        word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
        
        if word in meme_dict.keys():
            print(meme_dict[word])
        else:
            print("La palabra no está registrada")
    elif option == 2: 
        add = input("Agregue la nueva palabra en mayusculas: ")
        value = input("Agregue el significado: ")
        meme_dict[add] = value
        print("Palabra agregada exitosamente")
    elif option == 3: 
        print("Programa finalizado")
        break 
    else: 
        print("Ingrese una opción correcta.")



        
    
