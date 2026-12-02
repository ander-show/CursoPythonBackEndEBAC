# Dado uma array meu_array 
# Retorne verdadeiro se algum valor aparecer pelo menos duas vezes no array
# Retorne falso se cada elemento for distinto

meu_array = [1,1,1,3,3,4,3,2,2]

# Chave - valor

meu_dicionario = {}

for numero in meu_array:
    if numero not in meu_dicionario:
        meu_dicionario[numero] = 1
    else:
        meu_dicionario[numero] += 1
        
for chave, valor in meu_dicionario.items():
    if valor >= 2:
        print(True)
    else:
        print(False)