# main.py
# Programa principal: exibe o menu e chama as operações da lista.

from aluno import Aluno
from lista_encadeada import ListaEncadeada


def ler_inteiro(mensagem):
    # Repete a pergunta até o usuário digitar um número inteiro válido
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido! Digite um número inteiro.")


def ler_texto(mensagem):
    # Repete a pergunta até o usuário digitar algo não vazio
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Este campo não pode ficar vazio.")


def mostrar_menu():
    print("\n===== SISTEMA DE GERENCIAMENTO DE ACADEMIA =====")
    print("1 - Cadastrar aluno")
    print("2 - Remover aluno")
    print("3 - Buscar aluno")
    print("4 - Listar alunos")
    print("5 - Registrar presença")
    print("0 - Sair")


def main():
    lista = ListaEncadeada()

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            matricula = ler_inteiro("Matrícula: ")
            # Verifica duplicidade antes de pedir o resto dos dados
            if lista.buscar(matricula) is not None:
                print("Erro: já existe um aluno com essa matrícula.")
                continue
            nome = ler_texto("Nome: ")
            idade = ler_inteiro("Idade: ")
            telefone = ler_texto("Telefone: ")

            aluno = Aluno(matricula, nome, idade, telefone)
            if lista.cadastrar(aluno):
                print("Aluno cadastrado com sucesso!")
            else:
                print("Erro: já existe um aluno com essa matrícula.")

        elif opcao == "2":
            if lista.esta_vazia():
                print("A lista está vazia. Nenhum aluno para remover.")
                continue
            matricula = ler_inteiro("Matrícula do aluno a remover: ")
            if lista.remover(matricula):
                print("Aluno removido com sucesso!")
            else:
                print("Erro: aluno não cadastrado.")

        elif opcao == "3":
            if lista.esta_vazia():
                print("A lista está vazia. Nenhum aluno cadastrado.")
                continue
            matricula = ler_inteiro("Matrícula do aluno: ")
            aluno = lista.buscar(matricula)
            if aluno is not None:
                print("Aluno encontrado:")
                print(aluno)
            else:
                print("Erro: aluno não encontrado.")

        elif opcao == "4":
            if lista.esta_vazia():
                print("A lista está vazia. Nenhum aluno cadastrado.")
            else:
                print(f"\n--- Alunos cadastrados ({lista.tamanho}) ---")
                lista.listar()

        elif opcao == "5":
            if lista.esta_vazia():
                print("A lista está vazia. Nenhum aluno cadastrado.")
                continue
            matricula = ler_inteiro("Matrícula do aluno: ")
            if lista.registrar_presenca(matricula):
                print("Presença registrada com sucesso!")
            else:
                print("Erro: aluno inexistente.")

        elif opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break

        else:
            print("Opção inválida! Escolha um número do menu.")


# Garante que o menu só roda quando este arquivo é executado diretamente
if __name__ == "__main__":
    main()
