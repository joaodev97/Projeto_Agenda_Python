agenda = []

def salvar_contato():
   contato = {}
   contato ["nome"] = input("digite o nome: ")
   contato ["telefone"]  = input("digite o telefone: ")
   contato ["email"] = input("digite o email: ")
   contato ["favorito"] = False
   agenda.append(contato)
   print(f"o contato de {contato['nome']} foi salvo com sucesso")
   return

def ver_contatos(agenda):
   if not agenda:
      print("\n AGENDA VAZIA!!")
   else:
      print("\n LISTA DE CONTATOS")
      for indice, contato in enumerate(agenda, start=1):
         favorito = "★" if contato["favorito"] else " "
         print(f"{indice}- {favorito} nome: {contato["nome"]} telefone: {contato["telefone"]} email: {contato["email"]};")
   return

def editar_contato(agenda):
   ver_contatos(agenda)
   indice = input("Digite qual contato deseja editar: ")
   indice_editado = int(indice) - 1
   contato = agenda [indice_editado]
   novo_nome = input("altere o  nome: ")
   novo_telefone = input("altere o telefone: ")
   novo_email = input("altere o email: ")
   if indice_editado > 0 and indice_editado < len(agenda):
      contato ["nome"] = novo_nome
      contato ["telefone"] = novo_telefone
      contato ["email"] = novo_email
      print(f"contato de {novo_nome} editado com sucesso")
   else:
      print("Opçao invalida")
   return

def contato_favorito(agenda):
   ver_contatos(agenda)
   indice = input("selecione um contato para marcar/desmarcar como favorito: ")
   indice_editado = int(indice) - 1
   contato = agenda [indice_editado]
   if contato ["favorito"] == True:
      contato ["favorito"] = False
   else: 
      contato ["favorito"] = True
   print(f"status de favorito de {contato["nome"]} alterado com sucesso!")
   return  

def lista_favoritos(agenda):
   print("\n CONTATOS FAVORITOS:")
   for contato in agenda:
      if contato ["favorito"] == True:
         print(f"nome: {contato["nome"]} telefone: {contato["telefone"]} email: {contato["email"]};")
   return

def deletar(agenda):
   ver_contatos(agenda)
   indice = input("selecione um contato para deletar: ")
   indice_editado = int(indice) - 1
   contato = agenda [indice_editado]
   agenda.remove(contato)
   print("\n Lista de contatos atualizada!!!")
   ver_contatos(agenda)
   return
while True:
   print("\n MENU DE OPCÕES:")
   print("1. salvar novo contato")
   print("2. ver contatos salvos")
   print("3. editar contato")
   print("4. marcar ou desmarcar contato com favorito")
   print("5. ver contatos favoritos")
   print("6. deletar contato")
   print("7. sair")
   escolha = input("digite a opção desejada: ")

   if escolha == "1":
     salvar_contato()
   elif escolha == "2":
     ver_contatos(agenda)
   elif escolha == "3":
      editar_contato(agenda)
   elif escolha == "4":
      contato_favorito(agenda)
   elif escolha == "5":
      lista_favoritos(agenda)
   elif escolha == "6":
      deletar(agenda)
   elif escolha == "7":
      break