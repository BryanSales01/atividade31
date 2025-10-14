# Crie um programa que permita até 3 tentativas de login. 
# Se o usuário errar o nome ou senha três vezes, o acesso deve ser bloqueado
# e o programa exibirá “Usuário bloqueado por excesso de tentativas.”

import os

nome = "João"
senha = 4321

verificar_nome = str(input("Digite seu Nome : "))

if verificar_nome == nome:
    print("Usuário Encontrado.")

else:
    print("Usuário Inválido ou não Encontrado.")
    os._exit(0)

verificar_senha = int(input("Digite sua Senha : "))

if verificar_senha != senha:
    print("Senha incorreta. Tente novamente")

else:
    print("Senha Correta!")

verificar_senha = int(input("Digite sua Senha : "))

if verificar_senha != senha:
    print("Senha incorreta. Tente novamente")

else:
    print("Senha Correta!")

verificar_senha = int(input("Digite sua senha: "))

if verificar_senha != senha:
    print("Usuário bloqueado por Excesso de Tentativas!")

else:
    print("Acesso Liberado!")