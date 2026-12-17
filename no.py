# no.py
# Classe que representa um nó da lista encadeada.
# Cada nó guarda um aluno e a referência para o próximo nó.

class No:
    def __init__(self, aluno):
        self.aluno = aluno      # Dado armazenado no nó
        self.proximo = None     # Referência para o próximo nó (None = fim da lista)
