print("Para saber qual sensor detectou a maior distância, informe os campos indicados abaixo!")
sensor1 = float(input("Por favor, insira o valor captado pelo sensor1 : "))
sensor2 = float(input("Por favor, insira o valor captado pelo sensor2 : "))
if sensor1 > sensor2:
    print("Sensor1 captou a maior distância!")
else:
    print("Sensor2 captou a maior distância")
