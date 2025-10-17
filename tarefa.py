# tarefa.py

class Tarefa:
    """Representa uma única tarefa com nome, descrição e status."""
    def __init__(self, nome, descricao):
        self.nome = nome
        self.descricao = descricao
        self.status = "em andamento"  # Status inicial padrão

    def marcar_concluida(self):
        """Muda o status da tarefa para 'concluída'."""
        if self.status == "concluída":
            raise Exception("A tarefa já está concluída.")
        self.status = "concluída"

    def marcar_em_andamento(self):
        """Muda o status da tarefa para 'em andamento'."""
        if self.status == "em andamento":
            raise Exception("A tarefa já está em andamento.")
        self.status = "em andamento"

class GerenciadorDeTarefas:
    """Gerencia a coleção de tarefas (adicionar, editar, excluir, etc.)."""
    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, nome, descricao):
        """Adiciona uma nova tarefa à lista, validando o nome."""
        if not nome or not nome.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        nova_tarefa = Tarefa(nome, descricao)
        self.tarefas.append(nova_tarefa)

    def marcar_como_concluida(self, indice_tarefa):
        """Marca uma tarefa específica como concluída."""
        self.tarefas[indice_tarefa].marcar_concluida()

    def marcar_como_em_andamento(self, indice_tarefa):
        """Marca uma tarefa específica como 'em andamento'."""
        self.tarefas[indice_tarefa].marcar_em_andamento()

    def editar_tarefa(self, indice_tarefa, nome, descricao):
        """Edita o nome e a descrição de uma tarefa existente."""
        if indice_tarefa >= len(self.tarefas) or indice_tarefa < 0:
            raise IndexError("Tarefa inexistente.")
        if not nome or not nome.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        
        self.tarefas[indice_tarefa].nome = nome
        self.tarefas[indice_tarefa].descricao = descricao

    def excluir_tarefa(self, indice_tarefa):
        """Remove uma tarefa da lista."""
        if indice_tarefa >= len(self.tarefas) or indice_tarefa < 0:
            raise IndexError("Tarefa inexistente.")
        self.tarefas.pop(indice_tarefa)