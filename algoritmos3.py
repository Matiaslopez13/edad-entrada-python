#Paso 1: Solicitar al usurio que ingrese la edad del cliente.
edad=int(input("Por favor, ingrese la edad del cliente: "))
#Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar.
if edad >=18: 
     print("Puedes ingresar")
elif edad<=18:
     print("Lo sentimos, no puedes ingresar")

#---------------------------------------------
#otra manera de hacer le mismo codigo:
    #permitido=true if edad>=18 else False
#---------------------------------------------