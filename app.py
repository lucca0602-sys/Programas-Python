tarefas=[]
def adicionar_tarefa():
    titulo=input("Digite o titulo da tarefa:  ")

    nova_tarefa={
        "tarefa": titulo,
        "concluida": False
    }
    tarefas.append(nova_tarefa)

def listar_tarefas():
    print("----- TAREFAS -----")
    for indice, dicionario in enumerate(tarefas, start=1):
         print(f"{indice}. {dicionario['tarefa']}")

def concluir_tarefa():
    listar_tarefas()
    numero_da_tarefa_concluida=int(input("Digite o numero da tarefa: "))
    indice = numero_da_tarefa_concluida-1
    if indice>=0 and indice < len(tarefas):
        tarefas[indice]["concluida"]=True
        print("Tarefa concluida!")
    
    else: 
        print("Tarefa inexistente")
    
def remover_tarefa():
    listar_tarefas()
    numero=int(input("Digite o numero da tarefa que deseja remover: "))
    indice=numero-1
    if indice>=0 and indice < len(tarefas):
        del tarefas[indice]

def fecha_programa():
    break


while True:
    print("===== ORGANIZADOR DE TAREFAS =====")

    print(" 1- Adicionar tarefa")
    print(" 2- Listar tarefas")
    print(" 3- Concluir tarefa")
    print(" 4- Remover tarefa")
    print(" 5- Sair")


    escolha=int(input("Digite o numero da ação que você deseja: "))


    if escolha== 1:
        adicionar_tarefa()

    elif escolha==2:
        listar_tarefas()

    elif escolha==3:
        concluir_tarefa()
    
    elif escolha==4:
        remover_tarefa()

    elif escolha==5:
        fecha_programa()

    else:
        print('Opção invalida!')