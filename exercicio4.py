# Dicionário para armazentamento de livros
livros = {}

# Lista para histórico de emprestimos
historico_emprestimos = []

# Função menu 
def exibir_menu():
    print("\n-----Biblioteca-----")
    print("1. adicionar livro")
    print("2. listar livros")
    print("3. remover livro")
    print("4. atualizar quantidade de livros")
    print("5. registrar empréstimo")
    print("6. exibir histórico de empréstimos")
    print("7. sair")
    
# Função add livro
def add_livro():
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    quantidade = input("Digite a quantidade de exemplares: ")
    
    if quantidade < 0:
        print("Erro: a quantidade nao pode ser negativa!")
        return
    if titulo in livros:
        print("Erro: o livro já esta cadastrado!")
        return
    
    livros[titulo] = {
        "autor" : autor,
        "quantidade" : quantidade
    }
    
    print("Livro cadastrado com sucesso!")
    
# Função listar livros
def listar_livros():
    if not livros:
        print("Nenhum livro cadastrado!")
        return
    
    print("\n-----Livros cadastrados----")
    
    for titulo in sorted(livros):
        autor = livros[titulo]["autor"]
        quantidade = livros[titulo]["quantidade"]
        
        print(f"{titulo} - {autor} - {quantidade} disponível(is)")
        
# Função remover livros
def remover_livros():
    titulo = input("Digite o título do livro que deseja remover!")
    
    if titulo in livros:
        del livros[titulo]
        print("Livro removido com sucesso!")
    else:
        print("Erro: Livro não encontrado!")
        
# Função atualizar quantidade
def atualizar_quantidade():
    titulo = input("Digite o título do livro: ")
    
    if titulo in livros:
        nova_quantidade = int(input("Digite a nova quantidade: "))
        
        if nova_quantidade < 0:
            print("Erro: a quantidade não pode ser negativa!")
            return
        
        livros[titulo]["quantidade"] = nova_quantidade
        print("Quantidade atualizada com sucesso!")
    else:
        print("Erro: Livro não encontrado!")
        
# Função registro empréstimos
def registrar_emprestimo():
    titulo = input("Digite o título do livro: ")
    
    if titulo in livros:
        quantidade = int(input("Digite a quantidade que deseja emprestar: "))
        
        disponivel = livros[titulo]["quantidade"]
        
        if quantidade <= 0:
            print("Erro: A quantidade deve ser maior que zero!")
            
        elif disponivel >= quantidade:
            livros[titulo]["quantidade"] -= quantidade
            
            historico_emprestimos.append({
                "titulo" : titulo,
                "quantidade" : quantidade
            })
            
            print("Empréstimo registrado com sucesso!")
            
        else:
            print("Erro: não há exemplares suficientes disponíveis.")
            print(f"Quantidade disponível: {quantidade}")
    else:
        print("Erro: livro não encontrado.")
        
# Função exibir histórico de emprestimos
def exibir_historico():
    if not historico_emprestimos:
        print("Nenhum empréstimo refistrado!")
    else:
        print("\n-----HISTÓRICO DE EMPRÉSTIMOS-----")
        
        for emprestimo in historico_emprestimos:
            print(
                f"Livro: {emprestimo['titulo']} - "
                f"Quantidade emprestada: {emprestimo['quantidade']}"
                )
                
# Loop programa
while True:
    exibir_menu()
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        add_livro()
        
    elif opcao == "2":
        listar_livros()
        
    elif opcao == "3":
        remover_livros()
        
    elif opcao == "4":
        atualizar_quantidade()
        
    elif opcao == "5":
        registrar_emprestimo()
        
    elif opcao == "6":
        exibir_historico()
        
    elif opcao == "7":
        print("Sistema encerrado, até logo!")
        break
    
    else:
        print("Opção inválida! Tente novamente.")