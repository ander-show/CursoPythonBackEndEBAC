# Dado um array meu_array de tamanho n, retorne o elemento majoritário.
# O elemento majoritário é aquele que aparece mais de [n/2] vezes.
# Você pode assumir que o elemento majoritário sempre existe no array

meu_array = [3,2,3]
# n é o tamanho do meu_array
n = len(meu_array)
# Item majoritário é o item que aparece mais de n/2 vezes
item_majoritario = n/2

meu_dicionario = {}

for item in meu_array:
    if item not in meu_dicionario:
        meu_dicionario[item] = 1
    else:
        meu_dicionario[item] += 1
        
print(meu_dicionario)

for chave, valor in meu_dicionario.item():
    if valor >= item_majoritario:
        print(chave)