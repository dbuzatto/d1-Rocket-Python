def listar_contatos(contatos):
    if not contatos:
        print("Nenhum contato encontrado.")
    else:
        print("Lista de Contatos:")
        for indice, contato in enumerate(contatos, start=1):
            print(f"\n{indice}. {contato['nome']} - {contato['telefone']}\n")