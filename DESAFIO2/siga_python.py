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


def registrar_notas(students):
    """Registra ou atualiza três notas após confirmação do usuário.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. As notas do estudante são alteradas somente ao confirmar.
    """
    print("\nREGISTRO DE NOTAS")
    registration = input("Matrícula: ").strip()
    student = buscar_estudante(students, registration)

    if student is None:
        print("Estudante não encontrado.")
        return

    print(f"Estudante: {student['name']}")
    new_grades = []

    for index in range(3):
        while True:
            try:
                grade = float(input(f"Nota {index + 1}: ").strip().replace(",", "."))
            except ValueError:
                print("Nota inválida. Digite um número entre 0 e 10.")
                continue

            if 0 <= grade <= 10:
                new_grades.append(grade)
                break
            print("A nota deve estar entre 0 e 10, inclusive.")

    print("\nNotas digitadas:")
    for index in range(3):
        print(f"Nota {index + 1}: {new_grades[index]}")

    while True:
        confirmation = input("Confirmar o registro das notas? (S/N): ").strip().upper()
        if confirmation == "S":
            student["grades"] = new_grades
            print("Notas registradas com sucesso.")
            return
        elif confirmation == "N":
            print("Registro cancelado. As notas anteriores foram preservadas.")
            return
        else:
            print("Opção inválida. Digite S para confirmar ou N para cancelar.")


def calcular_media(grades):
    """Calcula a média aritmética das três notas, sem arredondamento.

    Parâmetros:
        grades: lista com três notas; None indica uma nota não registrada.
    Retorno: média como float ou None caso alguma nota esteja pendente.
    """
    for grade in grades:
        if grade is None:
            return None

    return sum(grades) / 3


def classificar_situacao(average):
    """Classifica a situação acadêmica usando a média sem arredondá-la.

    Parâmetros:
        average: média calculada ou None quando há notas pendentes.
    Retorno: "Aprovado", "Recuperação", "Reprovado" ou "Notas pendentes".
    """
    if average is None:
        return "Notas pendentes"
    elif average >= 7:
        return "Aprovado"
    elif average >= 5:
        return "Recuperação"
    else:
        return "Reprovado"


def consultar_desempenho(students):
    """Consulta o desempenho de um estudante sem modificar seus dados.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Exibe o relatório ou informa ausência ou notas pendentes.
    """
    print("\nCONSULTA DE DESEMPENHO INDIVIDUAL")
    registration = input("Matrícula: ").strip()
    student = buscar_estudante(students, registration)

    if student is None:
        print("Estudante não encontrado.")
        return

    average = calcular_media(student["grades"])
    status = classificar_situacao(average)

    if average is None:
        print(f"Estudante: {student['name']}")
        print(f"Situação acadêmica: {status}")
        print("Ainda não é possível calcular o desempenho acadêmico: há notas pendentes.")
        return

    print("\nRELATÓRIO DE DESEMPENHO")
    print(f"Matrícula: {student['registration']}")
    print(f"Nome: {student['name']}")
    print(f"Turma: {student['class_name']}")
    for index in range(3):
        print(f"Nota {index + 1}: {student['grades'][index]}")
    print(f"Média: {average:.2f}")
    print(f"Situação acadêmica: {status}")


def resumo_turma(students):
    """Exibe os indicadores de uma turma sem modificar os dados cadastrados.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Exibe o resumo ou informa que a turma não possui estudantes.
    Apenas estudantes com três notas registradas entram na média e nas situações.
    """
    print("\nCONSULTA DE RESUMO DA TURMA")
    while True:
        class_name = input("Turma: ").strip()
        if class_name:
            break
        print("A turma não pode ficar vazia.")

    total_students = 0
    complete_students = 0
    approved_students = 0
    recovery_students = 0
    failed_students = 0
    total_averages = 0.0

    for student in students:
        if student["class_name"] == class_name:
            total_students += 1
            average = calcular_media(student["grades"])
            if average is not None:
                complete_students += 1
                total_averages += average
                status = classificar_situacao(average)
                if status == "Aprovado":
                    approved_students += 1
                elif status == "Recuperação":
                    recovery_students += 1
                elif status == "Reprovado":
                    failed_students += 1

    if total_students == 0:
        print(f"A turma {class_name} não possui estudantes cadastrados.")
        return

    print("\nRESUMO DA TURMA")
    print(f"Turma: {class_name}")
    print(f"Total de estudantes: {total_students}")
    print(f"Estudantes com notas completas: {complete_students}")
    print(f"Estudantes com notas pendentes: {total_students - complete_students}")
    print(f"Aprovados: {approved_students}")
    print(f"Em recuperação: {recovery_students}")
    print(f"Reprovados: {failed_students}")
    if complete_students > 0:
        class_average = total_averages / complete_students
        print(f"Média geral da turma: {class_average:.2f}")
    else:
        print("Média geral indisponível: nenhum estudante possui notas completas.")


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
            case "3":
                registrar_notas(students)
            case "4":
                consultar_desempenho(students)
            case "5":
                resumo_turma(students)
            case "0":
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Selecione uma opção de 0 a 5.")


if __name__ == "__main__":
    main()
