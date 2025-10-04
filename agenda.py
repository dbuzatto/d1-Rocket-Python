from funcoes.adicionar_contato import adicionar_contato
from funcoes.listar_contatos import listar_contatos
from funcoes.deletar_contato import deletar_contato
from funcoes.editar_contato import editar_contato
from funcoes.favoritar import favoritar_contato

print("\nBem-vindo à sua agenda pessoal!")

contatos = []
favoritos = []

while True:
    print("\nMenu:")
    print("1. Adicionar contato")
    print("2. Listar contatos")
    print("3. Deletar contato")
    print("4. Editar contato")
    print("5. Adicionar aos favoritos")
    print("6. Remover dos favoritos")
    print("7. Listar favoritos")
    print("8. Sair")

    escolha = input("Qual operação você deseja realizar? ")

    if escolha == '1':
        print("\nVocê escolheu adicionar um contato.")
        nome = input("Digite o nome do contato: ")
        telefone = input("Digite o telefone do contato: ")
        adicionar_contato(contatos, nome, telefone)
    elif escolha == '2':
        print("\nVocê escolheu listar os contatos.")
        listar_contatos(contatos)
    elif escolha == '3':
        print("\nVocê escolheu deletar um contato.")
        listar_contatos(contatos)
        indice = int(input(f"Digite o índice do contato que deseja deletar: "))
        deletar_contato(contatos, indice)
    elif escolha == '4':
        print("\nVocê escolheu editar um contato.")
        listar_contatos(contatos)
        indice = int(input(f"Digite o índice do contato que deseja editar: "))
        novo_nome = input("Digite o novo nome do contato: ")
        novo_telefone = input("Digite o novo telefone do contato: ")
        editar_contato(contatos, indice, novo_nome, novo_telefone)
    elif escolha == '5':
        print("\nVocê escolheu adicionar um contato aos favoritos.")
        listar_contatos(contatos)
        indice = int(input(f"Digite o índice do contato que deseja adicionar aos favoritos: "))
        favoritar_contato(contatos, favoritos, indice)
    elif escolha == '6':
        print("\nVocê escolheu remover um contato dos favoritos.")
        listar_contatos(favoritos)
        indice = int(input(f"Digite o índice do contato que deseja remover dos favoritos: "))
        deletar_contato(favoritos, indice)
    elif escolha == '7':
        print("\nVocê escolheu listar os contatos favoritos.")
        listar_contatos(favoritos)
    elif escolha == '8':
        print("Saindo da agenda.\nAté mais!")
        break