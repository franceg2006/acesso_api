from fastapi import FastAPI

app = FastAPI()

@app.get("/saudar/{nome}")
def ler_nome(nome: str):
    return {"mensagem": f"Olá, {nome}! Bem-vindo ao mundo onde tudo acontece."}

# Nova rota para somar dois números
@app.get("/somar")
def somar(n1: float, n2: float):
    return {"resultado": n1 + n2}    

    
