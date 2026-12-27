from fastapi import FastAPI, Request
from pydantic import BaseModel

class Tarefa(BaseModel):
    nome_tarefa: str
    descricao_tarefa: str
    concluída: bool = false

app = FastAPI()

tarefas = []

# Rota POST
@app.post("/tarefas")
def adicionar_tarefa(tarefa: Tarefa):

    for item in tarefas:
         if item.nome_tarefa == tarefa.nome_tarefa:
              raise HTTPException(status_code=400, detail="Tarefa já existe!")
         
    tarefas.append(tarefa)

    return {
        "message": "Tarefa adicionada com sucesso!",
        "tarefa": tarefa
    }

# Rota GET
@app.get("/tarefas")
def listar_tarefas():

    return tarefas  

# Rota PUT
@app.put("/tarefas/{nome_tarefa}")
def concluir_tarefa(nome_tarefa: str):

    for tarefa in tarefas:
        
        if tarefa.nome_tarefa == nome_tarefa:
            tarefa.concluída = True

            return {"message": "Tarefa concluída com sucesso!", "tarefa": tarefa}
        
    return {"message": "Tarefa não encontrada!"}

# Rota DELETE
@app.delete("/tarefas/{nome_tarefa}")
def deletar_tarefa(nome_tarefa: str):
        
        for tarefa in tarefas:
             
             if tarefa.nome_tarefa == nome_tarefa:
                  
                  tarefas.remove(tarefa)
                  
                  return {"message": "Tarefa deletada com sucesso!"}

        return {"message": "Tarefa não encontrada!"}