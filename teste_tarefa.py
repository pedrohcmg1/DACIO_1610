# test_tarefa.py

import unittest
from tarefa import GerenciadorDeTarefas

class TestGerenciadorDeTarefas(unittest.TestCase):

    def setUp(self):
        """Cria uma nova instância do gerenciador antes de cada teste."""
        self.gerenciador = GerenciadorDeTarefas()

    def test_deve_adicionar_tarefa_com_sucesso(self):
        # Ação
        self.gerenciador.adicionar_tarefa("Aprender TDD", "Estudar o ciclo Red-Green-Refactor.")
        
        # Verificação
        self.assertEqual(len(self.gerenciador.tarefas), 1)
        self.assertEqual(self.gerenciador.tarefas[0].nome, "Aprender TDD")
        self.assertEqual(self.gerenciador.tarefas[0].status, "em andamento")

    def test_deve_rejeitar_tarefa_sem_nome(self):
        with self.assertRaisesRegex(ValueError, "O nome da tarefa não pode ser vazio."):
            self.gerenciador.adicionar_tarefa("", "Descrição qualquer")

    def test_deve_marcar_tarefa_como_concluida(self):
        self.gerenciador.adicionar_tarefa("Estudar Python", "Ver aulas de classes e objetos.")
        self.gerenciador.marcar_como_concluida(0)
        self.assertEqual(self.gerenciador.tarefas[0].status, "concluída")

    def test_nao_deve_marcar_tarefa_ja_concluida_novamente(self):
        self.gerenciador.adicionar_tarefa("Tarefa 1", "Desc 1")
        self.gerenciador.marcar_como_concluida(0)
        with self.assertRaisesRegex(Exception, "A tarefa já está concluída."):
            self.gerenciador.marcar_como_concluida(0)

    def test_deve_marcar_tarefa_como_em_andamento(self):
        self.gerenciador.adicionar_tarefa("Tarefa Concluída", "Desc")
        self.gerenciador.marcar_como_concluida(0) # Primeiro concluímos
        
        # Ação: reabrir a tarefa
        self.gerenciador.marcar_como_em_andamento(0) 
        
        # Verificação
        self.assertEqual(self.gerenciador.tarefas[0].status, "em andamento")

    def test_nao_deve_marcar_em_andamento_tarefa_que_ja_esta_em_andamento(self):
        self.gerenciador.adicionar_tarefa("Tarefa em Andamento", "Desc")
        with self.assertRaisesRegex(Exception, "A tarefa já está em andamento."):
            self.gerenciador.marcar_como_em_andamento(0)

    def test_deve_editar_nome_e_descricao_da_tarefa(self):
        self.gerenciador.adicionar_tarefa("Nome Antigo", "Desc Antiga")
        novo_nome, nova_descricao = "Nome Novo", "Desc Nova"
        
        self.gerenciador.editar_tarefa(0, novo_nome, nova_descricao)
        
        self.assertEqual(self.gerenciador.tarefas[0].nome, novo_nome)
        self.assertEqual(self.gerenciador.tarefas[0].descricao, nova_descricao)

    def test_deve_lancar_erro_ao_tentar_editar_tarefa_inexistente(self):
        with self.assertRaisesRegex(IndexError, "Tarefa inexistente."):
            self.gerenciador.editar_tarefa(99, "Nome", "Desc")

    def test_deve_excluir_tarefa_com_sucesso(self):
        self.gerenciador.adicionar_tarefa("Para Excluir", "Desc")
        self.assertEqual(len(self.gerenciador.tarefas), 1)
        
        self.gerenciador.excluir_tarefa(0)
        
        self.assertEqual(len(self.gerenciador.tarefas), 0)

    def test_deve_lancar_erro_ao_tentar_excluir_tarefa_inexistente(self):
        with self.assertRaisesRegex(IndexError, "Tarefa inexistente."):
            self.gerenciador.excluir_tarefa(99)

if __name__ == '__main__':
    unittest.main(verbosity=2)