def favoritar_contato(contatos, favoritos, indice):
    if 0 <= indice <= len(contatos):
        contato = contatos[indice - 1]
        if contato not in favoritos:
            favoritos.append(contato)
            print(f"Contato '{contato['nome']}' adicionado aos favoritos.")
        else:
            print(f"Contato '{contato['nome']}' já está nos favoritos.")
    else:
        print("Índice inválido. Nenhum contato foi adicionado aos favoritos.")