def exibir_menu():
    """Exibe as opções do menu principal."""
    print("\nSIGA-PYTHON | MENU PRINCIPAL\n")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Registrar notas")
    print("4 - Consultar desempenho individual")
    print("5 - Consultar resumo da turma")
    print("0 - Encerrar aplicação")


def main():
    """Mantém o menu disponível até o usuário selecionar 0."""
    while True:
        exibir_menu()
        option = input("\nSelecione uma opção: ").strip()

        match option:
            case "1" | "2" | "3" | "4" | "5":
                print("Funcionalidade em desenvolvimento.")
            case "0":
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Selecione uma opção de 0 a 5.")


if __name__ == "__main__":
    main()
