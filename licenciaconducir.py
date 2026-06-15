edad = int(input("ingrese la edad de la persona"))

if edad>=0:
    print("ingrese su edad bien porfavor")
elif edad<16:
    print("todavia no puede conducir")
elif edad<18:
    print("puedes sacar una licencia estandar")
elif edad<70:
    print("necesitas una licencia especial")
elif edad<100:
    print("no puedes manejar por tu edad avanzada")        
