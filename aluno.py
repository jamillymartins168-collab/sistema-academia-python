# aluno.py
# Classe que representa um aluno da academia.

class Aluno:
    def __init__(self, matricula, nome, idade, telefone):
        # Dados básicos do aluno
        self.matricula = matricula
        self.nome = nome
        self.idade = idade
        self.telefone = telefone
        # Todo aluno começa com zero presenças
        self.presencas = 0

    def registrar_presenca(self):
        # Soma uma presença ao aluno
        self.presencas += 1

    def __str__(self):
        # Define como o aluno aparece quando usamos print()
        return (f"Matrícula: {self.matricula} | Nome: {self.nome} | "
                f"Idade: {self.idade} | Telefone: {self.telefone} | "
                f"Presenças: {self.presencas}")
