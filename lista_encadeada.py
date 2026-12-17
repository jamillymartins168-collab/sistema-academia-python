from no import No

class ListaEncadeada:
    def __init__(self):
        self.cabeca = None   # Primeiro nó da lista (None = lista vazia)
        self.tamanho = 0     # Quantidade de alunos cadastrados

    def esta_vazia(self):
        # A lista está vazia quando não existe primeiro nó
        return self.cabeca is None

    def buscar(self, matricula):
        # Percorre a lista do início ao fim procurando a matrícula
        atual = self.cabeca
        while atual is not None:
            if atual.aluno.matricula == matricula:
                return atual.aluno       # Encontrou: devolve o aluno
            atual = atual.proximo        # Avança para o próximo nó
        return None                      # Não encontrou

    def cadastrar(self, aluno):
        # Não permite matrícula duplicada
        if self.buscar(aluno.matricula) is not None:
            return False

        novo_no = No(aluno)

        # Caso 1: lista vazia, o novo nó vira a cabeça
        if self.esta_vazia():
            self.cabeca = novo_no
        else:
            # Caso 2: percorre até o último nó e liga o novo no final
            atual = self.cabeca
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo_no

        self.tamanho += 1
        return True

    def remover(self, matricula):
        # Lista vazia: não há o que remover
        if self.esta_vazia():
            return False

        # Caso 1: o aluno a remover está na cabeça
        if self.cabeca.aluno.matricula == matricula:
            self.cabeca = self.cabeca.proximo
            self.tamanho -= 1
            return True

        # Caso 2: procura o nó guardando também o nó anterior
        anterior = self.cabeca
        atual = self.cabeca.proximo
        while atual is not None:
            if atual.aluno.matricula == matricula:
                # "Pula" o nó atual, retirando-o da lista
                anterior.proximo = atual.proximo
                self.tamanho -= 1
                return True
            anterior = atual
            atual = atual.proximo

        return False  # Matrícula não encontrada

    def listar(self):
        # Mostra todos os alunos, do primeiro ao último
        atual = self.cabeca
        while atual is not None:
            print(atual.aluno)
            atual = atual.proximo

    def registrar_presenca(self, matricula):
        # Usa a busca para localizar o aluno
        aluno = self.buscar(matricula)
        if aluno is None:
            return False
        aluno.registrar_presenca()
        return True
