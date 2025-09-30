def deletar_contato(contatos, indice):
    try:
        contato_removido = contatos.pop(indice - 1)
        print(f"\nContato {contato_removido['nome']} - {contato_removido['telefone']} deletado com sucesso!")
    except IndexError:
        print("\nÍndice inválido. Nenhum contato foi deletado.")