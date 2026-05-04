# Importar OS para limpar o terminal.
import os

# OS system cls limpa o terminal
os.system('cls')

# Declaração das variáveis
nota1 = float(input("Digite sua nota do primeiro trimestre::"))
nota2 = float(input("Digite sua nota do segundo trimestre::"))
nota3 = float(input("Digite sua nota do terceiro trimestre::"))
media_minima = 6
resultado = nota1 + nota2 + nota3

# Verifica se o resultado é positivo ou negativo.
if resultado >= media_minima:
    print(f"Você passou de ano com {resultado} de média!")
else:
    print(f"Você reprovou de ano com {resultado} de média.")



