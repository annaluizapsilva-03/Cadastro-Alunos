alunos = []


def linha():
    print("=" * 50)


def menu():
    linha()
    print("🎓 SISTEMA DE CADASTRO DE ALUNOS")
    linha()
    print("[1] Cadastrar aluno")
    print("[2] Listar alunos")
    print("[3] Buscar aluno")
    print("[4] Remover aluno")
    print("[5] Sair")
    linha()


def cadastrar():
    linha()
    print("📌 CADASTRO DE ALUNO")
    linha()

    nome = input("Nome: ")
    idade = input("Idade: ")
    curso = input("Curso: ")

    aluno = {
        "nome": nome,
        "idade": idade,
        "curso": curso
    }

    alunos.append(aluno)

    print("\n✅ Aluno cadastrado com sucesso!")


def listar():
    linha()
    print("📋 ALUNOS CADASTRADOS")
    linha()

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    for i, aluno in enumerate(alunos, start=1):
        print(f"""
Aluno {i}
Nome : {aluno['nome']}
Idade: {aluno['idade']}
Curso: {aluno['curso']}
------------------------------
""")


def buscar():
    linha()
    print("🔍 BUSCAR ALUNO")
    linha()

    nome = input("Digite o nome: ")

    for aluno in alunos:
        if aluno["nome"].lower() == nome.lower():
            print("\nAluno encontrado!\n")
            print(f"Nome : {aluno['nome']}")
            print(f"Idade: {aluno['idade']}")
            print(f"Curso: {aluno['curso']}")
            return

    print("❌ Aluno não encontrado.")


def remover():
    linha()
    print("🗑️ REMOVER ALUNO")
    linha()

    nome = input("Digite o nome: ")

    for aluno in alunos:
        if aluno["nome"].lower() == nome.lower():
            alunos.remove(aluno)
            print("✅ Aluno removido com sucesso!")
            return

    print("❌ Aluno não encontrado.")


while True:

    menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        buscar()

    elif opcao == "4":
        remover()

    elif opcao == "5":
        linha()
        print("👋 Programa encerrado. Até logo!")
        linha()
        break

    else:
        print("❌ Opção inválida.")