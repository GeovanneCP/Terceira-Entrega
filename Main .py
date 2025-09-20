import datetime


def mostrar_menu_principal():
    print("\n===== SISTEMA DE CONSULTAS =====")
    print("1. Menu Pacientes")
    print("2. Menu Consultas")
    print("3. Sair")


def menu_pacientes():
    print("\n--- MENU PACIENTES ---")
    print("1. Cadastrar paciente")
    print("2. Listar pacientes")
    print("3. Alterar paciente")
    print("4. Excluir paciente")
    print("5. Voltar ao menu principal")


def menu_consultas():
    print("\n--- MENU CONSULTAS ---")
    print("1. Agendar consulta")
    print("2. Listar consultas")
    print("3. Alterar consulta")
    print("4. Cancelar consulta")
    print("5. Voltar ao menu principal")


def validar_nome(nome):
    return nome.replace(" ", "").isalpha()


def validar_cpf(cpf):
    return cpf.isdigit() and len(cpf) == 11


def validar_telefone(telefone):
    return telefone.isdigit() and (8 <= len(telefone) <= 11)


def cadastrar_paciente(pacientes):
    
    while True:
        nome = input("Nome do paciente: ").strip()
        if not validar_nome(nome):
            print(" Nome inválido! Digite apenas letras.")
        else:
            break

   
    while True:
        cpf = input("CPF do paciente (somente números): ").strip()
        if not validar_cpf(cpf):
            print(" CPF inválido! Deve conter 11 dígitos numéricos.")
            continue
        if any(p["cpf"] == cpf for p in pacientes):
            print(" Já existe um paciente cadastrado com esse CPF!")
            continue
        break

   
    while True:
        telefone = input("Telefone do paciente (8 a 11 dígitos): ").strip()
        if not validar_telefone(telefone):
            print(" Telefone inválido! Digite entre 8 e 11 números.")
            continue
        if any(p["telefone"] == telefone for p in pacientes):
            print(" Já existe um paciente cadastrado com esse telefone!")
            continue
        break

    paciente = {"nome": nome, "cpf": cpf, "telefone": telefone}
    pacientes.append(paciente)
    print(f" Paciente '{nome}' cadastrado com sucesso.")
    return pacientes


def listar_pacientes(pacientes):
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return
    print("\n--- Lista de Pacientes ---")
    for i, paciente in enumerate(pacientes):
        print(f"{i + 1}. {paciente['nome']} - CPF: {paciente['cpf']} - Tel: {paciente['telefone']}")


def alterar_paciente(pacientes):
    listar_pacientes(pacientes)
    try:
        indice = int(input("Escolha o número do paciente para alterar: ")) - 1
        if indice < 0 or indice >= len(pacientes):
            raise IndexError("Paciente não encontrado.")

        
        while True:
            nome = input("Novo nome (Enter para manter): ").strip()
            if nome and not validar_nome(nome):
                print(" Nome inválido! Digite apenas letras.")
            else:
                if nome:
                    pacientes[indice]["nome"] = nome
                break

        
        while True:
            cpf = input("Novo CPF (11 dígitos, Enter para manter): ").strip()
            if cpf:
                if not validar_cpf(cpf):
                    print(" CPF inválido!")
                    continue
                if any(i != indice and p["cpf"] == cpf for i, p in enumerate(pacientes)):
                    print(" Já existe outro paciente com esse CPF!")
                    continue
                pacientes[indice]["cpf"] = cpf
            break

        
        while True:
            telefone = input("Novo telefone (Enter para manter): ").strip()
            if telefone:
                if not validar_telefone(telefone):
                    print(" Telefone inválido!")
                    continue
                if any(i != indice and p["telefone"] == telefone for i, p in enumerate(pacientes)):
                    print(" Já existe outro paciente com esse telefone!")
                    continue
                pacientes[indice]["telefone"] = telefone
            break

        print(" Dados do paciente alterados com sucesso.")
    except (ValueError, IndexError) as e:
        print(f" Erro: {e}")
    return pacientes


def excluir_paciente(pacientes, consultas):
    listar_pacientes(pacientes)
    try:
        indice = int(input("Escolha o número do paciente para excluir: ")) - 1
        if indice < 0 or indice >= len(pacientes):
            raise IndexError("Paciente não encontrado.")

        paciente = pacientes.pop(indice)

        consultas = [c for c in consultas if c['paciente']['cpf'] != paciente['cpf']]

        print(f" Paciente '{paciente['nome']}' e suas consultas foram excluídos.")
    except (ValueError, IndexError) as e:
        print(f" Erro: {e}")
    return pacientes, consultas


def agendar_consulta(pacientes, consultas):
    if not pacientes:
        print(" Cadastre pelo menos um paciente antes de agendar uma consulta.")
        return consultas

    listar_pacientes(pacientes)

    try:
        indice = int(input("Escolha o número do paciente para agendar: ")) - 1
        if indice < 0 or indice >= len(pacientes):
            raise IndexError("Paciente inválido.")
        paciente = pacientes[indice]

        
        while True:
            data = input("Data da consulta (dd/mm/aaaa): ").strip()
            hora = input("Hora da consulta (hh:mm): ").strip()
            try:
                data_consulta = datetime.datetime.strptime(f"{data} {hora}", "%d/%m/%Y %H:%M")
            except ValueError:
                print(" Data ou hora inválida! Digite no formato correto.")
                continue

           
            conflito = False
            for consulta in consultas:
                if consulta['paciente']['cpf'] == paciente['cpf'] and consulta['data'] == data_consulta:
                    print(" O paciente já tem uma consulta nesse horário!")
                    conflito = True
                    break
                if consulta['data'] == data_consulta:
                    print(" Já existe uma consulta agendada nesse horário!")
                    conflito = True
                    break
            if conflito:
                continue
            break

        consulta = {"paciente": paciente, "data": data_consulta}
        consultas.append(consulta)
        print(f" Consulta agendada para {paciente['nome']} em {data_consulta.strftime('%d/%m/%Y %H:%M')}.")
    except (ValueError, IndexError) as e:
        print(f" Erro: {e}")
    return consultas


def listar_consultas(consultas):
    if not consultas:
        print("Nenhuma consulta agendada.")
        return
    print("\n--- Consultas Agendadas ---")
    for i, consulta in enumerate(consultas):
        nome = consulta['paciente']['nome']
        data = consulta['data'].strftime("%d/%m/%Y %H:%M")
        print(f"{i+1}. Paciente: {nome} | Data: {data}")


def alterar_consulta(consultas):
    listar_consultas(consultas)
    try:
        indice = int(input("Escolha o número da consulta para alterar: ")) - 1
        if indice < 0 or indice >= len(consultas):
            raise IndexError("Consulta não encontrada.")

        while True:
            data = input("Nova data (dd/mm/aaaa): ").strip()
            hora = input("Nova hora (hh:mm): ").strip()
            try:
                nova_data = datetime.datetime.strptime(f"{data} {hora}", "%d/%m/%Y %H:%M")
            except ValueError:
                print(" Data ou hora inválida! Digite novamente.")
                continue
            consultas[indice]["data"] = nova_data
            break

        print(" Consulta alterada com sucesso.")
    except (ValueError, IndexError) as e:
        print(f" Erro: {e}")
    return consultas


def cancelar_consulta(consultas):
    listar_consultas(consultas)
    try:
        indice = int(input("Escolha o número da consulta para cancelar: ")) - 1
        if indice < 0 or indice >= len(consultas):
            raise IndexError("Consulta não encontrada.")

        consulta = consultas.pop(indice)
        print(f" Consulta do paciente {consulta['paciente']['nome']} cancelada.")
    except (ValueError, IndexError) as e:
        print(f" Erro: {e}")
    return consultas


def main():
    pacientes = []
    consultas = []

    while True:
        mostrar_menu_principal()
        escolha = input("Escolha uma opção: ")

        if escolha == "1":  
            while True:
                menu_pacientes()
                op = input("Escolha uma opção: ")

                if op == "1":
                    pacientes = cadastrar_paciente(pacientes)
                elif op == "2":
                    listar_pacientes(pacientes)
                elif op == "3":
                    pacientes = alterar_paciente(pacientes)
                elif op == "4":
                    pacientes, consultas = excluir_paciente(pacientes, consultas)
                elif op == "5":
                    break
                else:
                    print(" Opção inválida.")

        elif escolha == "2":  
            while True:
                menu_consultas()
                op = input("Escolha uma opção: ")

                if op == "1":
                    consultas = agendar_consulta(pacientes, consultas)
                elif op == "2":
                    listar_consultas(consultas)
                elif op == "3":
                    consultas = alterar_consulta(consultas)
                elif op == "4":
                    consultas = cancelar_consulta(consultas)
                elif op == "5":
                    break
                else:
                    print(" Opção inválida.")

        elif escolha == "3":
            print(" Finalizando o sistema. Até logo!")
            break
        else:
            print(" Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
