"""Testes automatizados do SIGA-Python, usando somente a biblioteca padrão.

Execute na raiz: python -B -m unittest discover -s tests -v
"""
import ast
import contextlib
import copy
import io
import unittest
from pathlib import Path
from unittest.mock import patch
import runpy


SOURCE = Path(__file__).resolve().parents[1] / "DESAFIO2" / "siga_python.py"
APP = runpy.run_path(str(SOURCE))


def student(registration="1", grades=None, class_name="A", name="Ana"):
    """Cria um cadastro independente para cada cenário de teste."""
    return {"registration": registration, "name": name, "age": 20,
            "class_name": class_name,
            "grades": [None, None, None] if grades is None else grades.copy()}


class SigaTests(unittest.TestCase):
    """Verifica entradas, saídas, cálculos e preservação dos cadastros."""

    def call(self, function, *args, answers=()):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as prompt:
            with contextlib.redirect_stdout(output):
                result = APP[function](*args)
        self.assertEqual(prompt.call_count, len(answers))
        return result, output.getvalue()

    def test_rf01_menu_and_invalid_option(self):
        _, output = self.call("main", answers=["inválida", "0"])
        self.assertIn("Opção inválida", output)
        self.assertIn("Aplicação encerrada.", output)
        self.assertEqual(output.count("SIGA-PYTHON | MENU PRINCIPAL"), 2)

    def test_rf02_registration_validation(self):
        students = [student()]
        self.call("cadastrar_estudante", students, answers=[
            "", "1", " 2 ", "", " Bia ", "abc", "2.5", "0", "-1", "21", "", " B "])
        self.assertEqual(students[1], {"registration": "2", "name": "Bia",
                         "age": 21, "class_name": "B", "grades": [None] * 3})
        self.assertIs(APP["buscar_estudante"](students, "2"), students[1])
        self.assertIsNone(APP["buscar_estudante"](students, "999"))

    def test_rf03_listing_order_and_empty(self):
        students = [student("2", name="Bia"), student("1")]
        original = copy.deepcopy(students)
        _, output = self.call("listar_estudantes", students)
        self.assertLess(output.index("Nome: Bia"), output.index("Nome: Ana"))
        self.assertEqual(students, original)
        self.assertIn("Nenhum estudante", self.call("listar_estudantes", [])[1])

    def test_rf04_grades_validation_update_cancel(self):
        students = [student()]
        self.call("registrar_notas", students, answers=[
            "1", "abc", "11", "-1", "nan", "inf", "0", "7,5", "10", "x", "s"])
        self.assertEqual(students[0]["grades"], [0.0, 7.5, 10.0])
        original = copy.deepcopy(students)
        self.call("registrar_notas", students, answers=["1", "1", "2", "3", "n"])
        self.assertEqual(students, original)
        self.call("registrar_notas", students, answers=["1", "6", "7", "8", "S"])
        self.assertEqual(students[0]["grades"], [6.0, 7.0, 8.0])
        self.assertIn("não encontrado", self.call("registrar_notas", students, answers=["9"])[1])

    def test_rf05_average_and_classification(self):
        for grades in [[None]*3, [None, 8, 9], [8, None, 9], [8, 9, None]]:
            self.assertIsNone(APP["calcular_media"](grades))
        self.assertEqual(APP["calcular_media"]([0, 0, 0]), 0.0)
        self.assertIsInstance(APP["calcular_media"]([6, 7, 8]), float)
        for average, expected in [(None, "Notas pendentes"), (0, "Reprovado"),
                (4.999, "Reprovado"), (5, "Recuperação"), (5.001, "Recuperação"),
                (6.999, "Recuperação"), (7, "Aprovado"), (7.001, "Aprovado")]:
            with self.subTest(average=average):
                self.assertEqual(APP["classificar_situacao"](average), expected)

    def test_rf06_report_and_pending(self):
        students = [student("1", [6.999, 7, 7]), student("2")]
        original = copy.deepcopy(students)
        _, output = self.call("consultar_desempenho", students, answers=["1"])
        self.assertIn("Média: 7.00", output)
        self.assertIn("Situação acadêmica: Recuperação", output)
        self.assertIn("notas pendentes", self.call("consultar_desempenho", students, answers=["2"])[1])
        self.assertIn("não encontrado", self.call("consultar_desempenho", students, answers=["9"])[1])
        self.assertEqual(students, original)

    def test_rf07_classes_and_indicators(self):
        students = [student("1", [9]*3), student("2", [6]*3), student("3", [0]*3),
                    student("4"), student("5", [10]*3, "B")]
        original = copy.deepcopy(students)
        _, output = self.call("resumo_turma", students, answers=["", " A "])
        for expected in ["Total de estudantes: 4", "notas completas: 3", "notas pendentes: 1",
                         "Aprovados: 1", "Em recuperação: 1", "Reprovados: 1", "Média geral da turma: 5.00"]:
            self.assertIn(expected, output)
        self.assertIn("10.00", self.call("resumo_turma", students, answers=["B"])[1])
        self.assertIn("não possui estudantes", self.call("resumo_turma", [], answers=["A"])[1])
        self.assertIn("indisponível", self.call("resumo_turma", [student()], answers=["A"])[1])
        self.assertEqual(students, original)

    def test_rf08_change_and_cancel(self):
        students = [student("1", [7, 8, 9]), student("2")]
        original = copy.deepcopy(students)
        self.call("alterar_cadastro", students, answers=["1", "Bia", "21", "B", "x", "n"])
        self.assertEqual(students, original)
        grades = students[0]["grades"]
        self.call("alterar_cadastro", students, answers=[
            "1", "", "Bia", "abc", "1.5", "0", "-1", "21", "", "B", "x", "s"])
        self.assertEqual(students[0], {"registration": "1", "name": "Bia", "age": 21,
                                     "class_name": "B", "grades": [7, 8, 9]})
        self.assertIs(students[0]["grades"], grades)
        self.assertEqual(students[1], original[1])
        self.assertIn("não encontrado", self.call("alterar_cadastro", students, answers=["9"])[1])
        self.assertIn("notas completas: 0", self.call("resumo_turma", students, answers=["A"])[1])
        self.assertIn("Média geral da turma: 8.00", self.call("resumo_turma", students, answers=["B"])[1])

    def test_rf08_delete_cancel_order_and_last(self):
        students = [student("1", [0]*3), student("2", [10]*3), student("3", [5]*3)]
        original = copy.deepcopy(students)
        self.call("excluir_estudante", students, answers=["2", "x", "n"])
        self.assertEqual(students, original)
        self.assertIn("não encontrado", self.call("excluir_estudante", students, answers=["9"])[1])
        self.call("excluir_estudante", students, answers=["2", "x", "s"])
        self.assertEqual(students, [original[0], original[2]])
        self.assertIn("Média geral da turma: 2.50", self.call("resumo_turma", students, answers=["A"])[1])
        self.call("excluir_estudante", students, answers=["1", "S"])
        self.call("excluir_estudante", students, answers=["3", "S"])
        self.assertEqual(students, [])

    def test_rf09_matrix_mapping_copy_and_dynamic(self):
        students = [student("1", [0, 5, 10]), student("2"), student("3", [10, 7, 8])]
        original = copy.deepcopy(students)
        matrix, registrations = APP["gerar_matriz_notas"](students)
        self.assertEqual(matrix, [[0, 5, 10], [10, 7, 8]])
        self.assertEqual(registrations, ["1", "3"])
        matrix[0][0] = 99
        self.assertEqual(students, original)
        students[0]["grades"] = [1, 2, 3]
        self.assertEqual(APP["gerar_matriz_notas"](students)[0][0], [1, 2, 3])

    def test_rf09_column_indicators_and_empty(self):
        students = [student("1", [0, 5, 10]), student("2", [10, 7, 8])]
        original = copy.deepcopy(students)
        _, output = self.call("visualizar_matriz_notas", students)
        for expected in ["Avaliação 1: média 5.00 | maior 10.00 | menor 0.00",
                         "Avaliação 2: média 6.00 | maior 7.00 | menor 5.00",
                         "Avaliação 3: média 9.00 | maior 10.00 | menor 8.00"]:
            self.assertIn(expected, output)
        self.assertEqual(students, original)
        for data in [[], [student()]]:
            self.assertEqual(APP["gerar_matriz_notas"](data), ([], []))
            self.assertIn("Não há estudantes", self.call("visualizar_matriz_notas", data)[1])


    def test_rf10_statistics_values_and_preservation(self):
        students = [student("1", [0]*3), student("2", [5]*3), student("3", [7]*3),
                    student("4", [10]*3, "B"), student("5")]
        original = copy.deepcopy(students)
        statistics = APP["calcular_estatisticas"](students)
        self.assertEqual(statistics, {"count": 4, "average": 5.5, "highest": 10.0,
            "lowest": 0.0, "approved": 2, "recovery": 1, "failed": 1,
            "approval_rate": 50.0, "recovery_rate": 25.0, "failure_rate": 25.0,
            "spread": 10.0})
        _, output = self.call("analisar_estatisticas", students)
        for expected in ["Média geral: 5.50", "Maior média: 10.00", "Menor média: 0.00",
                         "aprovação: 50.00%", "recuperação: 25.00%", "reprovação: 25.00%",
                         "Desvio entre extremos: 10.00"]:
            self.assertIn(expected, output)
        self.assertEqual(students, original)

    def test_rf10_empty_single_and_no_rounding(self):
        for students in [[], [student()], [student(grades=[None, 10, 10])]]:
            self.assertIsNone(APP["calcular_estatisticas"](students))
            self.assertIn("não há avaliações completas", self.call("analisar_estatisticas", students)[1])
        statistics = APP["calcular_estatisticas"]([student(grades=[0]*3)])
        self.assertEqual(statistics["average"], 0.0)
        self.assertEqual(statistics["spread"], 0.0)
        self.assertEqual(statistics["failure_rate"], 100.0)
        statistics = APP["calcular_estatisticas"]([student(grades=[6.999, 7, 7])])
        self.assertLess(statistics["average"], 7)
        self.assertEqual(statistics["recovery_rate"], 100.0)


    def test_rf11_ranking_order_ties_and_preservation(self):
        students = [student("1", [7]*3, name="Zeca"), student("2", [7]*3, name="ana"),
                    student("3", [10]*3, name="Bia"), student("4"),
                    student("5", [0]*3, name="Caio"), student("6", [7]*3, name="ana")]
        original = copy.deepcopy(students)
        ranking = APP["gerar_ranking"](students)
        self.assertEqual([entry["registration"] for entry in ranking], ["3", "2", "6", "1", "5"])
        _, output = self.call("consultar_ranking", students)
        self.assertIn("1º | Matrícula: 3 | Nome: Bia | Média: 10.00 | Situação: Aprovado", output)
        self.assertIn("5º | Matrícula: 5", output)
        ranking[0]["name"] = "Alteração temporária"
        self.assertEqual(students, original)
        students[0]["grades"] = [10]*3
        self.assertEqual(APP["gerar_ranking"](students)[1]["registration"], "1")

    def test_rf11_empty_and_precise_order(self):
        for students in [[], [student()]]:
            self.assertEqual(APP["gerar_ranking"](students), [])
            self.assertIn("Não há estudantes", self.call("consultar_ranking", students)[1])
        ranking = APP["gerar_ranking"]([student("1", [6.999, 7, 7], name="Ana"),
                                        student("2", [7]*3, name="Zeca")])
        self.assertEqual([entry["registration"] for entry in ranking], ["2", "1"])
        self.assertEqual(ranking[1]["status"], "Recuperação")


    def test_rf12_recursive_search_positions_and_base_cases(self):
        students = [student(str(index)) for index in range(30)]
        original = copy.deepcopy(students)
        for registration in ["0", "15", "29", "999"]:
            with self.subTest(registration=registration):
                self.assertIs(APP["buscar_estudante_recursivo"](students, registration, 0),
                              APP["buscar_estudante"](students, registration))
        for index in [-1, 30, 31]:
            self.assertIsNone(APP["buscar_estudante_recursivo"](students, "0", index))
        self.assertIsNone(APP["buscar_estudante_recursivo"]([], "0", 0))
        self.assertIsNone(APP["buscar_estudante_recursivo"](students, "0", 1))
        self.assertIs(APP["buscar_estudante_recursivo"](students, "15", 15), students[15])
        self.assertEqual(students, original)

    def test_rf12_query_and_explicit_recursion(self):
        for registration in ["1", "999"]:
            _, output = self.call("consultar_busca_recursiva", [student()], answers=[registration])
            self.assertIn("mesmo resultado", output)
            self.assertIn("Nome: Ana" if registration == "1" else "não encontrado", output)
        tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
        function = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                        and node.name == "buscar_estudante_recursivo")
        self.assertFalse(any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(function)))
        self.assertTrue(any(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                            and node.func.id == function.name for node in ast.walk(function)))


    def test_rf13_recursive_sum_and_base_cases(self):
        for averages in [[], [0], [7], [0, 5, 7, 10], [4.999, 5.001, 6.999, 7.001]]:
            original = averages.copy()
            self.assertAlmostEqual(APP["somar_medias_recursivo"](averages), sum(averages))
            self.assertEqual(averages, original)
        self.assertEqual(APP["somar_medias_recursivo"]([1, 2, 3], 1), 5.0)
        self.assertEqual(APP["somar_medias_recursivo"]([1, 2, 3], 3), 0.0)
        tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
        function = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                        and node.name == "somar_medias_recursivo")
        self.assertFalse(any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(function)))
        self.assertTrue(any(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                            and node.func.id == function.name for node in ast.walk(function)))

    def test_rf13_query_excludes_pending_and_skips_empty_recursion(self):
        students = [student("1", [0]*3), student("2", [5]*3), student("3", [7]*3), student("4")]
        original = copy.deepcopy(students)
        _, output = self.call("consultar_media_recursiva", students)
        for expected in ["Estudantes avaliados: 3", "Soma das médias: 12.00", "Média geral: 4.00"]:
            self.assertIn(expected, output)
        self.assertEqual(students, original)
        namespace = APP["consultar_media_recursiva"].__globals__
        with patch.dict(namespace, {"somar_medias_recursivo": unittest.mock.Mock(
                side_effect=AssertionError("Recursão desnecessária"))}):
            for data in [[], [student()]]:
                self.assertIn("indisponível", self.call("consultar_media_recursiva", data)[1])

    def test_rf12_rf13_recursion_limits_do_not_close_application(self):
        for query, recursive, answers in [
                ("consultar_busca_recursiva", "buscar_estudante_recursivo", ["1"]),
                ("consultar_media_recursiva", "somar_medias_recursivo", [])]:
            namespace = APP[query].__globals__
            with patch.dict(namespace, {recursive: unittest.mock.Mock(side_effect=RecursionError)}):
                _, output = self.call(query, [student(grades=[7]*3)], answers=answers)
            self.assertIn("limite de recursão", output)


    def test_rf14_consolidated_counts_weighted_average_and_ties(self):
        students = [student("1", [10]*3, "B", "Zeca"),
                    student("2", [10]*3, "A", "Ana"),
                    student("3", [0]*3, "C", "Davi"),
                    student("4", [0]*3, "C", "Bia"),
                    student("5", [5]*3, "C", "Caio"),
                    student("6", class_name="D")]
        original = copy.deepcopy(students)
        _, output = self.call("gerar_relatorio_consolidado", students)
        for expected in ["Quantidade de turmas: 4", "Total de estudantes: 6",
                         "avaliações completas: 5", "avaliações pendentes: 1",
                         "Aprovados: 2", "Em recuperação: 1", "Reprovados: 2",
                         "Média geral da instituição: 5.00",
                         "Estudante com maior média: Ana | Matrícula: 2 | Média: 10.00",
                         "Estudante com menor média: Bia | Matrícula: 4 | Média: 0.00",
                         "Turma com maior média: A | Média: 10.00"]:
            self.assertIn(expected, output)
        self.assertEqual(students, original)

    def test_rf14_empty_pending_single_zero(self):
        for students, total_classes in [([], 0), ([student(), student("2", class_name="B")], 2)]:
            _, output = self.call("gerar_relatorio_consolidado", students)
            self.assertIn(f"Quantidade de turmas: {total_classes}", output)
            self.assertIn("avaliações completas: 0", output)
            self.assertIn("Média geral da instituição: indisponível", output)
            self.assertIn("Turma com maior média: indisponível", output)
        _, output = self.call("gerar_relatorio_consolidado", [student(grades=[0]*3)])
        self.assertIn("Média geral da instituição: 0.00", output)
        self.assertIn("Estudante com maior média: Ana", output)
        self.assertIn("Estudante com menor média: Ana", output)
        self.assertIn("Turma com maior média: A | Média: 0.00", output)

    def test_rf14_refresh_after_changes_and_deletion(self):
        students = [student("1", [10]*3, "A", "Ana"), student("2", [5]*3, "B", "Bia")]
        self.call("alterar_cadastro", students, answers=["1", "Ana", "21", "B", "S"])
        _, output = self.call("gerar_relatorio_consolidado", students)
        self.assertIn("Quantidade de turmas: 1", output)
        self.assertIn("Turma com maior média: B | Média: 7.50", output)
        self.call("excluir_estudante", students, answers=["1", "S"])
        _, output = self.call("gerar_relatorio_consolidado", students)
        self.assertIn("Total de estudantes: 1", output)
        self.assertIn("Aprovados: 0", output)
        self.assertIn("Média geral da instituição: 5.00", output)
        self.assertIn("Estudante com maior média: Bia", output)


    def test_rf15_menu_all_options_and_integrated_flow(self):
        answers = ["14", "1", "1", "Ana", "20", "A", "1", "2", "Bia", "21", "B",
                   "2", "3", "1", "6", "7", "8", "S", "4", "1", "5", "A",
                   "6", "1", "Ana Nova", "22", "B", "S",
                   "8", "9", "10", "11", "1", "12", "13",
                   "7", "1", "S", "5", "B", "8", "9", "10", "11", "1", "12", "13", "0"]
        _, output = self.call("main", answers=answers)
        for option in range(14):
            self.assertIn(f"{option} - ", output)
        for expected in ["Selecione uma opção de 0 a 13", "Estudante cadastrado com sucesso",
                         "LISTAGEM DE ESTUDANTES", "Notas registradas com sucesso",
                         "RELATÓRIO DE DESEMPENHO", "RESUMO DA TURMA",
                         "Cadastro alterado com sucesso", "MATRIZ DE NOTAS", "ANÁLISE ESTATÍSTICA",
                         "RANKING ACADÊMICO", "BUSCA RECURSIVA", "mesmo resultado",
                         "MÉDIA POR RECURSIVIDADE", "RELATÓRIO CONSOLIDADO",
                         "Média geral da instituição: 7.00", "Turma com maior média: B | Média: 7.00",
                         "Estudante excluído com sucesso", "Média geral da instituição: indisponível",
                         "Aplicação encerrada"]:
            self.assertIn(expected, output)
        self.assertNotIn("Funcionalidade em desenvolvimento", output)

    def test_rf15_empty_database_all_queries(self):
        _, output = self.call("main", answers=["2", "3", "9", "4", "9", "5", "A",
            "6", "9", "7", "9", "8", "9", "10", "11", "9", "12", "13", "0"])
        self.assertIn("Nenhum estudante cadastrado", output)
        self.assertIn("Quantidade de turmas: 0", output)
        self.assertIn("Total de estudantes: 0", output)
        self.assertIn("Aplicação encerrada", output)

    def test_audit_python310_documentation_no_external_dependencies(self):
        tree = ast.parse(SOURCE.read_text(encoding="utf-8"), feature_version=(3, 10))
        functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
        self.assertTrue(functions)
        for function in functions:
            with self.subTest(function=function.name):
                doc = ast.get_docstring(function)
                self.assertIsNotNone(doc)
                self.assertIn("Parâmetros:", doc)
                self.assertIn("Retorno:", doc)
        self.assertFalse(any(isinstance(node, ast.Global) for node in ast.walk(tree)))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                self.assertTrue(all(alias.name == "unicodedata" for alias in node.names))
            elif isinstance(node, ast.ImportFrom):
                self.assertEqual(node.module, "unicodedata")
        self.assertFalse(any(isinstance(node, (ast.Assign, ast.AnnAssign)) for node in tree.body))

    def test_audit_all_new_queries_preserve_students(self):
        students = [student("1", [10, 7, 8], "B", "Zeca"), student("2"),
                    student("3", [5, 5, 5], "A", "Ana")]
        original = copy.deepcopy(students)
        for function in ["visualizar_matriz_notas", "analisar_estatisticas", "consultar_ranking",
                         "consultar_media_recursiva", "gerar_relatorio_consolidado"]:
            self.call(function, students)
            self.assertEqual(students, original, function)
        self.call("consultar_busca_recursiva", students, answers=["3"])
        self.assertEqual(students, original)

    def test_audit_new_indicators_refresh_after_grade_change_and_delete(self):
        students = [student("1", [10]*3), student("2", [5]*3)]
        self.call("registrar_notas", students, answers=["1", "0", "0", "0", "S"])
        self.assertEqual(APP["gerar_matriz_notas"](students)[0], [[0]*3, [5]*3])
        self.assertEqual(APP["gerar_ranking"](students)[0]["registration"], "2")
        self.assertEqual(APP["calcular_estatisticas"](students)["average"], 2.5)
        self.call("excluir_estudante", students, answers=["2", "S"])
        self.assertEqual(APP["gerar_matriz_notas"](students), ([[0]*3], ["1"]))
        self.assertEqual(len(APP["gerar_ranking"](students)), 1)
        self.assertEqual(APP["calcular_estatisticas"](students)["failure_rate"], 100.0)
        self.assertIn("Média geral: 0.00", self.call("consultar_media_recursiva", students)[1])


    def test_normalized_keys_accents_case_and_combining_characters(self):
        for text, expected in [("Álvaro", "alvaro"), ("ÁLGEBRA", "algebra"),
                               ("João", "joao"), ("Érica", "erica"),
                               ("A\u0301lvaro", "alvaro"), ("Ção", "cao"), ("", "")]:
            with self.subTest(text=text):
                self.assertEqual(APP["normalizar_chave"](text), expected)

    def test_rf11_accented_ties_preserve_spelling_and_stability(self):
        students = [student("1", [7]*3, name="Bruno"),
                    student("2", [7]*3, name="Álvaro"),
                    student("3", [7]*3, name="alvaro"),
                    student("4", [7]*3, name="ÁLVARO"),
                    student("5", [8]*3, name="Zélia")]
        original = copy.deepcopy(students)
        ranking = APP["gerar_ranking"](students)
        self.assertEqual([entry["registration"] for entry in ranking], ["5", "2", "3", "4", "1"])
        self.assertEqual([entry["name"] for entry in ranking], ["Zélia", "Álvaro", "alvaro", "ÁLVARO", "Bruno"])
        _, output = self.call("consultar_ranking", students)
        self.assertIn("Nome: Álvaro | Média: 7.00", output)
        self.assertEqual(students, original)

    def test_rf14_accented_student_and_class_ties(self):
        students = [student("1", [7]*3, "Biologia", "Bruno"),
                    student("2", [7]*3, "ÁLGEBRA", "álvaro")]
        original = copy.deepcopy(students)
        _, output = self.call("gerar_relatorio_consolidado", students)
        self.assertIn("Estudante com maior média: álvaro | Matrícula: 2 | Média: 7.00", output)
        self.assertIn("Estudante com menor média: álvaro | Matrícula: 2 | Média: 7.00", output)
        self.assertIn("Turma com maior média: ÁLGEBRA | Média: 7.00", output)
        self.assertEqual(students, original)

    def test_rf14_normalization_does_not_merge_classes(self):
        students = [student("1", [7]*3, "Álgebra"), student("2", [7]*3, "algebra")]
        _, output = self.call("gerar_relatorio_consolidado", students)
        self.assertIn("Quantidade de turmas: 2", output)
        self.assertIn("Turma com maior média: Álgebra | Média: 7.00", output)


if __name__ == "__main__":
    unittest.main()
