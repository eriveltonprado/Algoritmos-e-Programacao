def exibir_menu():
    """Exibe as opções do menu principal.

    Parâmetros: nenhum.
    Retorno: None.
    """
    print("\nSIGA-PYTHON | MENU PRINCIPAL\n")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Registrar notas")
    print("4 - Consultar desempenho individual")
    print("5 - Consultar resumo da turma")
    print("0 - Encerrar aplicação")


def buscar_estudante(students, registration):
    """Busca um estudante pela matrícula.

    Parâmetros:
        students: lista de estudantes cadastrados.
        registration: matrícula a procurar, como string.
    Retorno: dicionário do estudante encontrado ou None.
    """
    for student in students:
        if student["registration"] == registration:
            return student
    return None


def cadastrar_estudante(students):
    """Valida os dados e adiciona um estudante à lista.

    Parâmetros:
        students: lista de estudantes que receberá o novo cadastro.
    Retorno: None. A lista recebida é alterada diretamente.
    """
    print("\nCADASTRO DE ESTUDANTE")

    while True:
        registration = input("Matrícula: ").strip()
        if not registration:
            print("A matrícula não pode ficar vazia.")
        elif buscar_estudante(students, registration) is not None:
            print("Matrícula já cadastrada. Informe outra matrícula.")
        else:
            break

    while True:
        name = input("Nome: ").strip()
        if name:
            break
        print("O nome não pode ficar vazio.")

    while True:
        try:
            age = int(input("Idade: ").strip())
        except ValueError:
            print("Idade inválida. Digite um número inteiro positivo.")
            continue

        if age > 0:
            break
        print("A idade deve ser maior que zero.")

    while True:
        class_name = input("Turma: ").strip()
        if class_name:
            break
        print("A turma não pode ficar vazia.")

    student = {
        "registration": registration,
        "name": name,
        "age": age,
        "class_name": class_name,
        "grades": [None, None, None],
    }
    students.append(student)
    print("Estudante cadastrado com sucesso.")


def listar_estudantes(students):
    """Exibe os estudantes na ordem de cadastro, sem alterar seus dados.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None.
    """
    if not students:
        print("Nenhum estudante cadastrado.")
        return

    print("\nLISTAGEM DE ESTUDANTES")
    for student in students:
        print("\n------------------------------")
        print(f"Matrícula: {student['registration']}")
        print(f"Nome: {student['name']}")
        print(f"Idade: {student['age']}")
        print(f"Turma: {student['class_name']}")


def main():
    """Mantém o menu disponível até o usuário selecionar 0.

    Parâmetros: nenhum.
    Retorno: None.
    """
    students = []

    while True:
        exibir_menu()
        option = input("\nSelecione uma opção: ").strip()

        match option:
            case "1":
                cadastrar_estudante(students)
            case "2":
                listar_estudantes(students)
            case "3" | "4" | "5":
                print("Funcionalidade em desenvolvimento.")
            case "0":
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Selecione uma opção de 0 a 5.")


if __name__ == "__main__":
    main()
