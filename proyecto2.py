print ("--- MENU---")

print ("1.Electronica")
print ("2.Farmacia")
print ("3. salir")
categoria = int(input("Selecciona la categoría: "))


match categoria:
    case 1:
        
        print("1.celular")
        print("2.tablet")
        print("3.laptop")
        print("4.salir")
        
        producto = input("selecciona un producto: ")
        if producto == "1":
            subtotal = 2000 * 0.16 
            total = subtotal + 2000
            print("tu total es: " ,total)

        elif producto == "2":
            subtotal = 3000 * 0.16
            total = subtotal + 3000
            print(" tu total es: ", total)

        elif producto =="3":
            subtotal = 15000 * 0.16
            total = subtotal + 15000
            print ("tu total es: ", total)

        elif producto =="4":
            print ("gracias por su compra")

        else: 
            print ("opcion no valida")

    case 2:
        categoria == 2
        print("1.paracetamol")
        print("2.diclofenaco")
        print("3.tempra")
        print("4. salir")

        producto = input("selecciona un producto: ")
        if producto == "1":
            subtotal = 50* 0.16 
            total = subtotal + 50
            print("tu total es: " ,total)

        elif producto == "2":
            subtotal = 30 * 0.16
            total = subtotal + 30
            print(" tu total es: ", total)

        elif producto =="3":
            subtotal = 60 * 0.16
            total = subtotal + 60
            print ("tu total es: ", total)

        elif producto =="4":
            print ("gracias por su compra")

        else: 
            print ("opcion no valida")