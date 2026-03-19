if __name__ == "__main__":
    from holaMundo import HolaMundo
    from operacionesMatematicas import OperacionesMatematicas
    from persona import persona
    from cuadrado import cuadrado   
    from rectangulo import rectangulo
    from triangulo import triangulo
    operaciones = OperacionesMatematicas()

print("Hola este es el programa principal")
print("Seleccione la clase a probar")
print("1. HolaMundo")
print("2. persona")
print("3.calcular area y perimetro")
print("4. operaciones matematicas")
opcion = int(input("Ingrese el número de la clase a probar: "))
if opcion == 1:
    saludo = HolaMundo("Hola Mundo ciencia de datos, programacion con clase")
    print(saludo)
elif opcion == 2:
    print("Ingresa tu nombre")
    nombre = input()
    print("Ingresa tu año de nacimiento")
    anio_nacimiento = int(input())
    persona1 = persona(nombre, anio_nacimiento, 0) 
    print(f"Hola {persona1.nombre}, tu edad es: {persona1.calcular_edad(2026)} años")
elif opcion == 3:
    print("Seleccione la figura para calcular área y perímetro")
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Triángulo")
    opcion_figura = int(input("Ingrese el número de la figura: "))

    if opcion_figura == 1:
        lado = float(input("Ingrese el lado del cuadrado: "))
        cuadrado1 = cuadrado(lado)
        area_cuadrado = cuadrado1.calcular_area()
        perimetro_cuadrado = cuadrado1.calcular_perimetro()
        print(f"Área del cuadrado: {area_cuadrado}")
        print(f"Perímetro del cuadrado: {perimetro_cuadrado}")
    elif opcion_figura == 2:
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))
        rectangulo1 = rectangulo(base, altura)
        area_rectangulo = rectangulo1.calcular_area()
        perimetro_rectangulo = rectangulo1.calcular_perimetro()
        print(f"Área del rectángulo: {area_rectangulo}")
        print(f"Perímetro del rectángulo: {perimetro_rectangulo}")
    elif opcion_figura == 3:
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        triangulo1 = triangulo(base, altura)
        area_triangulo = triangulo1.calcular_area()
        perimetro_triangulo = triangulo1.calcular_perimetro()
        print(f"Área del triángulo: {area_triangulo}")
        print(f"Perímetro del triángulo: {perimetro_triangulo}")

elif opcion == 4:
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    suma = operaciones.sumar(num1, num2)
    resta = operaciones.restar(num1, num2)
    multiplicacion = operaciones.multiplicar(num1, num2)
    division = operaciones.dividir(num1, num2)
    print(f"Suma: {suma}")
    print(f"Resta: {resta}")
    print(f"Multiplicación: {multiplicacion}")
    print(f"División: {division}")