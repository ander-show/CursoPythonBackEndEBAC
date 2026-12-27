# API de Livros

# Get, Post, Put, Delete

# Post - Adicionar novos livros (Create)
# Get - Buscar os dados dos livros (Read)
# Put - Atualizar informações dos livros (Update)
# Delete - Deletar informações dos livros (Delete)

# CRUD

# Create
# Read
# Update
# Delete

# Acessar Endpoint

# Path ou Rota são a mesma coisa
# Query strings

from fastapi import FastAPI, HTTPException

app = FastAPI()

meus_livros = {}

@app.get("/livros")
def get_livros():
    if not meus_livros:
        return{"message": "Não existe nenhum livro!"}
    else:
        return{"livros": meus_livros}

# Id do livro - nome do livro - autor do livro - ano de lançamento do livro #
@app.post("/adiciona")
def post_livros(id_livro: int, nome_livro: str, autor_livro: str, ano_livro: int):
    if id_livro in meus_livros:
        raise HTTPException(status_code=400, detail="Esse livro já existe, meu parceiro!")
    else:
        meus_livros[id_livro] = {"nome_livro": nome_livro, "autor_livro": autor_livro, "ano_livro": ano_livro}
        return {"message": "o livro foi criado com sucesso!"}

@app.put("/atualiza/{id_livro}")
def put_livros(id_livro: int, nome_livro: str, autor_livro: str, ano_livro: int):
    livro = meus_livros.get(id_livro)
    if not livro:
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    else:
        if nome_livro:
            livro["nome_livro"] = nome_livro
        if autor_livro:
            livro["autor_livro"] = autor_livro
        if ano_livro:
            livro["ano_livro"] = ano_livro

        return {"message": "As informações do seu livro foram atualizadas com sucesso!"}

@app.delete("/deletar/{id_livro}")
def delete_livro(id_livro: int):
    if id_livro not in meus_livros:
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    else:
        del meus_livros[id_livro]

        return {"message": "Seu livro foi deletado com sucesso!"}