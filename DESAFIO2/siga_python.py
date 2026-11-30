import unicodedata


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
    print("6 - Alterar cadastro")
    print("7 - Excluir estudante")
    print("8 - Visualizar matriz de notas")
    print("9 - Consultar análise estatística")
    print("10 - Consultar ranking acadêmico")
    print("11 - Realizar busca recursiva")
    print("12 - Consultar média por recursividade")
    print("13 - Gerar relatório consolidado")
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


def alterar_cadastro(students):
    """Altera nome, idade e turma após confirmação, preservando matrícula e notas.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Atualiza o cadastro somente quando a alteração é confirmada.
    """
    print("\nALTERAÇÃO DE CADASTRO")
    registration = input("Matrícula: ").strip()
    student = buscar_estudante(students, registration)
    if student is None:
        print("Estudante não encontrado.")
        return

    print("\nDados atuais:")
    listar_estudantes([student])
    print(f"Notas: {student['grades']}")

    while True:
        new_name = input("Novo nome: ").strip()
        if new_name:
            break
        print("O nome não pode ficar vazio.")

    while True:
        try:
            new_age = int(input("Nova idade: ").strip())
        except ValueError:
            print("Idade inválida. Digite um número inteiro positivo.")
            continue
        if new_age > 0:
            break
        print("A idade deve ser maior que zero.")

    while True:
        new_class_name = input("Nova turma: ").strip()
        if new_class_name:
            break
        print("A turma não pode ficar vazia.")

    print("\nNovos dados:")
    print(f"Nome: {new_name}")
    print(f"Idade: {new_age}")
    print(f"Turma: {new_class_name}")
    while True:
        confirmation = input("Confirmar a alteração? (S/N): ").strip().upper()
        if confirmation == "S":
            student["name"] = new_name
            student["age"] = new_age
            student["class_name"] = new_class_name
            print("Cadastro alterado com sucesso.")
            return
        elif confirmation == "N":
            print("Alteração cancelada. Os dados anteriores foram preservados.")
            return
        else:
            print("Opção inválida. Digite S para confirmar ou N para cancelar.")


def excluir_estudante(students):
    """Remove o cadastro e suas notas da lista após confirmação.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Preserva a lista caso a exclusão seja cancelada.
    """
    print("\nEXCLUSÃO DE ESTUDANTE")
    registration = input("Matrícula: ").strip()
    student = buscar_estudante(students, registration)
    if student is None:
        print("Estudante não encontrado.")
        return

    listar_estudantes([student])
    print(f"Notas: {student['grades']}")
    while True:
        confirmation = input("Confirmar a exclusão? (S/N): ").strip().upper()
        if confirmation == "S":
            students.remove(student)
            print("Estudante excluído com sucesso.")
            return
        elif confirmation == "N":
            print("Exclusão cancelada. Os dados foram preservados.")
            return
        else:
            print("Opção inválida. Digite S para confirmar ou N para cancelar.")


def gerar_matriz_notas(students):
    """Constrói uma matriz de notas completas e suas matrículas correspondentes.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: par (matrix, registrations), com listas na ordem de cadastro.
    As linhas são cópias das notas, geradas novamente a cada consulta.
    """
    matrix = []
    registrations = []
    for student in students:
        if calcular_media(student["grades"]) is not None:
            matrix.append(student["grades"].copy())
            registrations.append(student["registration"])
    return matrix, registrations


def visualizar_matriz_notas(students):
    """Exibe a matriz e a média, maior e menor nota de cada avaliação.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Informa quando não existem avaliações completas.
    """
    matrix, registrations = gerar_matriz_notas(students)
    if not matrix:
        print("Não há estudantes com avaliações completas para gerar a matriz.")
        return

    print("\nMATRIZ DE NOTAS")
    for row in range(len(matrix)):
        print(f"Matrícula: {registrations[row]}", end=" | ")
        for column in range(3):
            print(f"Nota {column + 1}: {matrix[row][column]:.2f}", end=" | ")
        print()

    print("\nINDICADORES POR AVALIAÇÃO")
    for column in range(3):
        total = 0.0
        highest = matrix[0][column]
        lowest = matrix[0][column]
        for row in range(len(matrix)):
            grade = matrix[row][column]
            total += grade
            if grade > highest:
                highest = grade
            if grade < lowest:
                lowest = grade
        print(f"Avaliação {column + 1}: média {total / len(matrix):.2f} | "
              f"maior {highest:.2f} | menor {lowest:.2f}")


def calcular_estatisticas(students):
    """Calcula indicadores apenas dos estudantes com avaliações completas.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: dicionário de indicadores sem arredondamento, ou None sem avaliados.
    """
    count = 0
    total = 0.0
    highest = None
    lowest = None
    approved = 0
    recovery = 0
    failed = 0
    for student in students:
        average = calcular_media(student["grades"])
        if average is not None:
            count += 1
            total += average
            if highest is None or average > highest:
                highest = average
            if lowest is None or average < lowest:
                lowest = average
            status = classificar_situacao(average)
            if status == "Aprovado":
                approved += 1
            elif status == "Recuperação":
                recovery += 1
            else:
                failed += 1

    if count == 0:
        return None
    return {
        "count": count,
        "average": total / count,
        "highest": highest,
        "lowest": lowest,
        "approved": approved,
        "recovery": recovery,
        "failed": failed,
        "approval_rate": approved / count * 100,
        "recovery_rate": recovery / count * 100,
        "failure_rate": failed / count * 100,
        "spread": highest - lowest,
    }


def analisar_estatisticas(students):
    """Apresenta os indicadores acadêmicos da instituição com duas casas decimais.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Informa quando não há avaliações completas.
    """
    statistics = calcular_estatisticas(students)
    if statistics is None:
        print("Não é possível gerar indicadores: não há avaliações completas.")
        return

    print("\nANÁLISE ESTATÍSTICA")
    print(f"Estudantes avaliados: {statistics['count']}")
    print(f"Média geral: {statistics['average']:.2f}")
    print(f"Maior média: {statistics['highest']:.2f}")
    print(f"Menor média: {statistics['lowest']:.2f}")
    print(f"Taxa de aprovação: {statistics['approval_rate']:.2f}%")
    print(f"Taxa de recuperação: {statistics['recovery_rate']:.2f}%")
    print(f"Taxa de reprovação: {statistics['failure_rate']:.2f}%")
    print(f"Desvio entre extremos: {statistics['spread']:.2f}")


def normalizar_chave(text):
    """Cria uma chave de comparação sem acentos ou diferenças de caixa.

    Parâmetros:
        text: nome ou turma cuja ordem alfabética será comparada.
    Retorno: nova string normalizada, preservando o texto original.
    """
    normalized_text = unicodedata.normalize("NFD", text.casefold())
    key = ""
    for character in normalized_text:
        if not unicodedata.combining(character):
            key += character
    return key


def gerar_ranking(students):
    """Gera uma lista independente ordenada por média decrescente e nome.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: lista de dicionários com matrícula, nome, média e situação.
    Empates usam o nome sem distinguir acentos, maiúsculas ou minúsculas.
    """
    ranking = []
    for student in students:
        average = calcular_media(student["grades"])
        if average is not None:
            ranking.append({
                "registration": student["registration"],
                "name": student["name"],
                "average": average,
                "status": classificar_situacao(average),
            })

    # Trocas de vizinhos ordenam apenas a lista temporária, mantendo os cadastros.
    for end in range(len(ranking) - 1, 0, -1):
        for index in range(end):
            current = ranking[index]
            next_student = ranking[index + 1]
            if (current["average"] < next_student["average"] or
                    (current["average"] == next_student["average"] and
                     normalizar_chave(current["name"]) > normalizar_chave(next_student["name"]))):
                ranking[index], ranking[index + 1] = next_student, current
    return ranking


def consultar_ranking(students):
    """Apresenta posição, matrícula, nome, média e situação no ranking atual.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Informa quando não há estudantes avaliados.
    """
    ranking = gerar_ranking(students)
    if not ranking:
        print("Não há estudantes com avaliações completas para gerar o ranking.")
        return
    print("\nRANKING ACADÊMICO")
    for index in range(len(ranking)):
        entry = ranking[index]
        print(f"{index + 1}º | Matrícula: {entry['registration']} | "
              f"Nome: {entry['name']} | Média: {entry['average']:.2f} | "
              f"Situação: {entry['status']}")


def buscar_estudante_recursivo(students, registration, index=0):
    """Busca uma matrícula recursivamente a partir de um índice.

    Parâmetros:
        students: lista de estudantes cadastrados.
        registration: matrícula procurada.
        index: posição inicial da busca, começando em zero.
    Retorno: estudante encontrado ou None quando o índice está fora da lista.
    """
    if index < 0 or index >= len(students):
        return None
    if students[index]["registration"] == registration:
        return students[index]
    return buscar_estudante_recursivo(students, registration, index + 1)


def consultar_busca_recursiva(students):
    """Consulta uma matrícula e compara as buscas recursiva e convencional.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Exibe o cadastro e informa se os resultados coincidem.
    """
    print("\nBUSCA RECURSIVA")
    registration = input("Matrícula: ").strip()
    conventional_student = buscar_estudante(students, registration)
    try:
        recursive_student = buscar_estudante_recursivo(students, registration, 0)
    except RecursionError:
        print("Não foi possível concluir a busca: limite de recursão do Python atingido.")
        return

    if recursive_student is None:
        print("Estudante não encontrado.")
    else:
        listar_estudantes([recursive_student])
    if recursive_student is conventional_student:
        print("As buscas recursiva e convencional retornaram o mesmo resultado.")
    else:
        print("As buscas retornaram resultados diferentes.")


def somar_medias_recursivo(averages, index=0):
    """Soma as médias por chamadas recursivas, sem modificar a lista.

    Parâmetros:
        averages: lista de médias numéricas de estudantes avaliados.
        index: posição inicial da soma, começando em zero.
    Retorno: soma das médias a partir do índice; 0.0 ao atingir o final.
    """
    if index < 0 or index >= len(averages):
        return 0.0
    return averages[index] + somar_medias_recursivo(averages, index + 1)


def consultar_media_recursiva(students):
    """Calcula a média institucional usando a soma recursiva das médias completas.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Exibe a média ou informa a ausência de avaliações completas.
    """
    averages = []
    for student in students:
        average = calcular_media(student["grades"])
        if average is not None:
            averages.append(average)

    if not averages:
        print("Média indisponível: não há avaliações completas para a soma recursiva.")
        return

    try:
        total = somar_medias_recursivo(averages)
    except RecursionError:
        print("Não foi possível concluir a soma: limite de recursão do Python atingido.")
        return
    print("\nMÉDIA POR RECURSIVIDADE")
    print(f"Estudantes avaliados: {len(averages)}")
    print(f"Soma das médias: {total:.2f}")
    print(f"Média geral: {total / len(averages):.2f}")


def gerar_relatorio_consolidado(students):
    """Apresenta os indicadores institucionais, destaques e melhor turma.

    Parâmetros:
        students: lista de estudantes cadastrados.
    Retorno: None. Nenhum dado cadastrado é modificado.
    Empates usam o nome sem distinguir acentos, maiúsculas ou minúsculas.
    """
    class_names = []
    for student in students:
        if student["class_name"] not in class_names:
            class_names.append(student["class_name"])

    statistics = calcular_estatisticas(students)
    complete_count = 0
    approved = 0
    recovery = 0
    failed = 0
    if statistics is not None:
        complete_count = statistics["count"]
        approved = statistics["approved"]
        recovery = statistics["recovery"]
        failed = statistics["failed"]

    print("\nRELATÓRIO CONSOLIDADO")
    print(f"Quantidade de turmas: {len(class_names)}")
    print(f"Total de estudantes: {len(students)}")
    print(f"Estudantes com avaliações completas: {complete_count}")
    print(f"Estudantes com avaliações pendentes: {len(students) - complete_count}")
    print(f"Aprovados: {approved}")
    print(f"Em recuperação: {recovery}")
    print(f"Reprovados: {failed}")
    if statistics is None:
        print("Média geral da instituição: indisponível.")
        print("Estudantes com maior e menor média: indisponíveis.")
        print("Turma com maior média: indisponível; não há avaliações completas.")
        return

    print(f"Média geral da instituição: {statistics['average']:.2f}")
    ranking = gerar_ranking(students)
    highest_student = ranking[0]
    lowest_student = ranking[0]
    # O primeiro nome de cada grupo empatado já está em ordem alfabética.
    for entry in ranking:
        if entry["average"] < lowest_student["average"]:
            lowest_student = entry
    print(f"Estudante com maior média: {highest_student['name']} | "
          f"Matrícula: {highest_student['registration']} | Média: {highest_student['average']:.2f}")
    print(f"Estudante com menor média: {lowest_student['name']} | "
          f"Matrícula: {lowest_student['registration']} | Média: {lowest_student['average']:.2f}")

    best_class = None
    best_average = None
    for class_name in class_names:
        class_students = []
        for student in students:
            if student["class_name"] == class_name:
                class_students.append(student)
        class_statistics = calcular_estatisticas(class_students)
        if class_statistics is not None:
            class_average = class_statistics["average"]
            if (best_average is None or class_average > best_average or
                    (class_average == best_average and
                     normalizar_chave(class_name) < normalizar_chave(best_class))):
                best_class = class_name
                best_average = class_average
    print(f"Turma com maior média: {best_class} | Média: {best_average:.2f}")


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
            case "6":
                alterar_cadastro(students)
            case "7":
                excluir_estudante(students)
            case "8":
                visualizar_matriz_notas(students)
            case "9":
                analisar_estatisticas(students)
            case "10":
                consultar_ranking(students)
            case "11":
                consultar_busca_recursiva(students)
            case "12":
                consultar_media_recursiva(students)
            case "13":
                gerar_relatorio_consolidado(students)
            case "0":
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Selecione uma opção de 0 a 13.")


if __name__ == "__main__":
    main()
