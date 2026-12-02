# Retorne a media de todos os salarios, com execeção do maior e menor

array_salarios = [4000, 3000, 1000, 2000]

novo_array = sorted(array_de_salarios)

novo_array.remove(novo_array[0])
novo_array.remove(novo_array[-1])

media_dos_salarios = 0

for salario in novo_array:
    media_dos_salarios += salario

print(media_dos_salarios // len(novo_array))