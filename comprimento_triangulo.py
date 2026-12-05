barra1 = float(input("Informe o comprimento da Barra1 : "))
barra2 = float(input("Informe o comprimento da Barra2 : "))
barra3 = float(input("Informe o comprimento da Barra3 : "))
if barra1 == barra2 == barra3 == barra1:
    print("O formato final da estrutura seá um triangulo Equilátero.")
elif barra1 == barra2 or barra2 == barra3 or barra1 == barra3:
    print("O formato final da estrutura seá um triangulo Isósceles.")
else:
    print("O formato final da estrutura será um triangulo Escaleno.")
