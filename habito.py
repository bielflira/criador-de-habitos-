import json
from datetime import date

ARQUIVO = "habitos.json"

def carregar():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except:
        return {}

def salvar(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def adicionar_habito(nome):
    dados = carregar()
    dados[nome] = []
    salvar(dados)

def concluir_habito(nome):
    dados = carregar()
    hoje = str(date.today())
    
    if nome in dados:
        if hoje not in dados[nome]:
            dados[nome].append(hoje)
            salvar(dados)
            print("Hábito concluído hoje!")
        else:
            print("Já foi marcado hoje.")
    else:
        print("Hábito não encontrado.")

# Exemplo de uso
adicionar_habito("Estudar Python")
concluir_habito("Estudar Python")
