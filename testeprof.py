#uso do comando while - Estrutura de repetição

'''
while x<10:
    print("ETEC - Belém - exibindo ",x)
    x=x+1
'''

nome=input("Digite o nome: ")
vezes=int(input("Digite numero repetição: "))
n=0
while n<=vezes:
    print(nome, "exibindo ",n," vezes")
    n=n+1