import random

lista = []
soma = 0
maior = 0
menor = 51
for chance in range(20):
    a = random.randint(1,50)
    soma += a
    lista.append(a)
    
    if a > maior:
     maior = a
    elif a < menor:
        menor = a
        
print(f"{lista}\n{soma}\n{maior}\n{menor}")