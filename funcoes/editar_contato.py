def editar_contato(contatos, indice, novo_nome, novo_telefone):
    try:
        contato = contatos[indice - 1]
        contato['nome'] = novo_nome
        contato['telefone'] = novo_telefone
        print(f"\nContato atualizado para {novo_nome} - {novo_telefone} com sucesso!")
    except IndexError:
        print("\nÍndice inválido. Nenhum contato foi editado.")