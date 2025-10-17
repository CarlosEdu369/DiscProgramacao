
'''Exercicio 3'''

'''print("Vou pedir-lhe dois números para x e y")
x = int(input("Escreva o primeiro número para x: \n"))
y = int(input("Escreva o segundo número para y: \n"))
resultado =(x+3*y)*(x-y)
print("O valor de (x+3+y)*(x-y) é" ,resultado)
'''

'''Exercicio 6'''

'''
tempo_necessario =int(input("Introduza um valor para tempo em horas: \n"))
distancia_percorrida =int(input("Introduza um valor para distancia em kilómetros: \n"))
horas=tempo_necessario
res=(distancia_percorrida/(horas/60))
metros=(distancia_percorrida*1000)
media=(distancia_percorrida/(metros*60))
print("A distância introduzida foi percorrida numa media de",res,"kilómetros por hora")
print("A distância introduzida foi percorrida numa media de",media,"metros por segundo")'''

'''
segundos=(int(input("Escreva um número em segundos\n")))
dia=60*60*24
numdias=segundos/dia
print("A quantidade de segundos que inseriu corresponde a ",numdias,"dias")'''


'''Exercicio 8'''
'''
y = input("introduza um numero entre 1 e 5\n")
while True:
    if y>=1 and y<=5:
        print("Número é válido e é:",y)
        break
    else:
        y=input("introduza um numero entre 1 e 5\n")
        break
'''

'''Exercicio 9'''

y=input("introduza 3 números\n")
x=input("\n")
z=input("\n")
if y>x and y>z:
    print("O maior nùmero inserido é:",y)

elif x>y and x>z:
    print("O maior número inserido é:",x)
else:
    print("O maior número inserido é:",z)

'''Exercicio 10'''
'''
y=input("Introduza um ano para saber se é bissexto\n")
if y
'''
'''Exercicio 11'''

numero_horas=int(input("Introduza um valor para horas trabalhadas numa semana tendo em conta horas extraordinárias\n"))
salario_hora=int(input("Introduza o valor do salário base semanal\n"))
horas_trabalhadas=int(input("Introduza o valor das horas trabalhadas"))
y=salario_hora/numero_horas
x=
if numero_horas<40:
    print("O seu salário semanal equivale a:",y)
elif numero_horas>40:
    print("O seu salário semanal equivale a:",x)
else:
    print("O seu salário semanal equivale a:")