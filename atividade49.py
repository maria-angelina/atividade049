# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.
quantidade = int(input("digite quantas atividades voce precisa realizar hoje: "))

for tarefa in range(1, quantidade + 1):
    print(f"tarefa {tarefa} concluida")
    print("todas as tarefas foram concluidas com sucesso!")