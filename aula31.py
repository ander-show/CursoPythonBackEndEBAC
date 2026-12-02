# Dado um array meu_array.
# Definimos uma soma acumulada de um array como runningSun[i] = sun(meu_array[0]+meu_array[i]).

# Explicação: A soma acumulada é obtida da seguinte maneira: (1, 1+2, 1+2+3, 1+2+3+4).

meu_array = [1,2,3,4]
resultado_array = []

contador = 0

for numero in meu_array:
    contador += numero
    resultado_array.append(contador)
    
print(resultado_array)