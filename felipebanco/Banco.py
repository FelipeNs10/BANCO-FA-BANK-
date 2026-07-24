# ==========================================
# SISTEMA BANCÁRIO - FA BANK
# ==========================================

clientes = []


# ==========================================
# CLASSIFICAR CLIENTE
# ==========================================

def classificar_cliente(valor):

    if 1000 <= valor < 50000:
        return "Classe Simples"

    elif 50000 <= valor < 1000000:
        return "Classe Média"

    elif 1000000 <= valor <= 100000000:
        return "Cliente de Grande Porte"

    else:
        return "Sem classificação"


# ==========================================
# ENCONTRAR CLIENTE
# ==========================================

def encontrar_cliente(nome):

    for cliente in clientes:

        if cliente["nome"].lower() == nome.lower():
            return cliente

    return None


# ==========================================
# CADASTRAR CLIENTE
# ==========================================

def cadastrar_cliente():

    print("\n========== CADASTRO - FA BANK ==========")

    nome = input("Digite o nome: ").strip()
    sobrenome = input("Digite o sobrenome: ").strip()
    telefone = input("Digite o telefone: ").strip()
    email = input("Digite o e-mail: ").strip()
    cep = input("Digite o CEP: ").strip()

    try:

        valor_financiamento = float(
            input(
                "Digite o valor para financiamento: R$ "
            )
        )

        saldo_inicial = float(
            input(
                "Digite o saldo inicial: R$ "
            )
        )

    except ValueError:

        print("\n❌ Digite somente números nos valores.")

        return

    classe = classificar_cliente(
        valor_financiamento
    )

    cliente = {

        "nome": nome,

        "sobrenome": sobrenome,

        "telefone": telefone,

        "email": email,

        "cep": cep,

        "valor_financiamento": valor_financiamento,

        "classe": classe,

        "saldo": saldo_inicial,

        "movimentacoes": []

    }

    clientes.append(cliente)

    print("\n✅ Cliente cadastrado com sucesso!")

    print(
        f"Cliente: "
        f"{nome} {sobrenome}"
    )

    print(
        f"Classe: {classe}"
    )

    print(
        f"Saldo inicial: "
        f"R$ {saldo_inicial:,.2f}"
    )


# ==========================================
# LISTAR CLIENTES
# ==========================================

def listar_clientes():

    print("\n========== CLIENTES - FA BANK ==========")

    if len(clientes) == 0:

        print(
            "\nNenhum cliente cadastrado."
        )

        return

    for numero, cliente in enumerate(
        clientes,
        start=1
    ):

        print(
            "\n--------------------------------"
        )

        print(
            f"CLIENTE Nº {numero}"
        )

        print(
            f"Nome: "
            f"{cliente['nome']} "
            f"{cliente['sobrenome']}"
        )

        print(
            f"Telefone: "
            f"{cliente['telefone']}"
        )

        print(
            f"E-mail: "
            f"{cliente['email']}"
        )

        print(
            f"CEP: "
            f"{cliente['cep']}"
        )

        print(
            f"Financiamento: "
            f"R$ {cliente['valor_financiamento']:,.2f}"
        )

        print(
            f"Classe: "
            f"{cliente['classe']}"
        )

        print(
            f"Saldo: "
            f"R$ {cliente['saldo']:,.2f}"
        )

    print(
        "\n--------------------------------"
    )


# ==========================================
# PROCURAR CLIENTE
# ==========================================

def procurar_cliente():

    if len(clientes) == 0:

        print(
            "\nNenhum cliente cadastrado."
        )

        return None

    nome = input(
        "\nDigite o nome do cliente: "
    ).strip()

    cliente = encontrar_cliente(nome)

    if cliente is None:

        print(
            "\n❌ Cliente não encontrado."
        )

        return None

    print(
        "\n✅ Cliente encontrado!"
    )

    print(
        f"Nome: "
        f"{cliente['nome']} "
        f"{cliente['sobrenome']}"
    )

    print(
        f"Classe: "
        f"{cliente['classe']}"
    )

    print(
        f"Saldo: "
        f"R$ {cliente['saldo']:,.2f}"
    )

    return cliente


# ==========================================
# LOBBY DO CLIENTE
# ==========================================

def entrar_lobby():

    cliente = procurar_cliente()

    if cliente is None:

        return

    print(
        "\n================================"
    )

    if cliente["classe"] == "Classe Simples":

        print(
            "🏦 LOBBY CLASSE SIMPLES"
        )

        print(
            "Atendimento padrão."
        )

        print(
            "Serviços bancários essenciais."
        )

    elif cliente["classe"] == "Classe Média":

        print(
            "🏦 LOBBY CLASSE MÉDIA"
        )

        print(
            "Atendimento prioritário."
        )

        print(
            "Benefícios financeiros especiais."
        )

    elif cliente["classe"] == "Cliente de Grande Porte":

        print(
            "🏦 LOBBY GRANDE PORTE"
        )

        print(
            "Atendimento Premium."
        )

        print(
            "Gerente exclusivo."
        )

        print(
            "Serviços personalizados."
        )

    else:

        print(
            "Cliente sem classificação."
        )

    print(
        "================================"
    )


# ==========================================
# DEPÓSITO
# ==========================================

def fazer_deposito():

    cliente = procurar_cliente()

    if cliente is None:

        return

    try:

        valor = float(
            input(
                "\nValor do depósito: R$ "
            )
        )

    except ValueError:

        print(
            "\n❌ Digite um valor válido."
        )

        return

    if valor <= 0:

        print(
            "\n❌ O valor deve ser maior que zero."
        )

        return

    cliente["saldo"] += valor

    cliente["movimentacoes"].append({

        "tipo": "Depósito",

        "valor": valor,

        "descricao": "Depósito realizado"

    })

    print(
        "\n✅ Depósito realizado!"
    )

    print(
        f"Novo saldo: "
        f"R$ {cliente['saldo']:,.2f}"
    )


# ==========================================
# SAQUE
# ==========================================

def fazer_saque():

    cliente = procurar_cliente()

    if cliente is None:

        return

    try:

        valor = float(
            input(
                "\nValor do saque: R$ "
            )
        )

    except ValueError:

        print(
            "\n❌ Digite um valor válido."
        )

        return

    if valor <= 0:

        print(
            "\n❌ O valor deve ser maior que zero."
        )

        return

    if valor > cliente["saldo"]:

        print(
            "\n❌ Saldo insuficiente."
        )

        return

    cliente["saldo"] -= valor

    cliente["movimentacoes"].append({

        "tipo": "Saque",

        "valor": valor,

        "descricao": "Saque realizado"

    })

    print(
        "\n✅ Saque realizado!"
    )

    print(
        f"Novo saldo: "
        f"R$ {cliente['saldo']:,.2f}"
    )


# ==========================================
# TRANSFERÊNCIA
# ==========================================

def fazer_transferencia():

    if len(clientes) < 2:

        print(
            "\nÉ necessário ter pelo menos "
            "dois clientes."
        )

        return

    print(
        "\n========== TRANSFERÊNCIA =========="
    )

    nome_origem = input(
        "Nome de quem vai enviar: "
    ).strip()

    cliente_origem = encontrar_cliente(
        nome_origem
    )

    if cliente_origem is None:

        print(
            "\n❌ Cliente de origem "
            "não encontrado."
        )

        return

    nome_destino = input(
        "Nome de quem vai receber: "
    ).strip()

    cliente_destino = encontrar_cliente(
        nome_destino
    )

    if cliente_destino is None:

        print(
            "\n❌ Cliente de destino "
            "não encontrado."
        )

        return

    if cliente_origem == cliente_destino:

        print(
            "\n❌ Não é possível transferir "
            "para a mesma pessoa."
        )

        return

    try:

        valor = float(
            input(
                "Valor da transferência: R$ "
            )
        )

    except ValueError:

        print(
            "\n❌ Digite um valor válido."
        )

        return

    if valor <= 0:

        print(
            "\n❌ O valor deve ser maior "
            "que zero."
        )

        return

    if valor > cliente_origem["saldo"]:

        print(
            "\n❌ Saldo insuficiente."
        )

        return

    cliente_origem["saldo"] -= valor

    cliente_destino["saldo"] += valor

    cliente_origem["movimentacoes"].append({

        "tipo": "Transferência enviada",

        "valor": valor,

        "descricao":
        f"Enviado para "
        f"{cliente_destino['nome']}"

    })

    cliente_destino["movimentacoes"].append({

        "tipo": "Transferência recebida",

        "valor": valor,

        "descricao":
        f"Recebido de "
        f"{cliente_origem['nome']}"

    })

    print(
        "\n✅ Transferência realizada!"
    )

    print(
        f"R$ {valor:,.2f} enviados para "
        f"{cliente_destino['nome']}."
    )


# ==========================================
# EXTRATO
# ==========================================

def mostrar_extrato():

    cliente = procurar_cliente()

    if cliente is None:

        return

    print(
        "\n========== EXTRATO - FA BANK =========="
    )

    print(
        f"Cliente: "
        f"{cliente['nome']} "
        f"{cliente['sobrenome']}"
    )

    print(
        f"Saldo atual: "
        f"R$ {cliente['saldo']:,.2f}"
    )

    movimentacoes = cliente[
        "movimentacoes"
    ]

    if len(movimentacoes) == 0:

        print(
            "\nNenhuma movimentação."
        )

        return

    for numero, movimento in enumerate(
        movimentacoes,
        start=1
    ):

        print(
            "\n--------------------------------"
        )

        print(
            f"Movimentação Nº {numero}"
        )

        print(
            f"Tipo: "
            f"{movimento['tipo']}"
        )

        print(
            f"Descrição: "
            f"{movimento['descricao']}"
        )

        print(
            f"Valor: "
            f"R$ {movimento['valor']:,.2f}"
        )


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu():

    while True:

        print(
            "\n================================"
        )

        print(
            "           FA BANK"
        )

        print(
            "================================"
        )

        print(
            "1 - Cadastrar cliente"
        )

        print(
            "2 - Listar clientes"
        )

        print(
            "3 - Procurar cliente"
        )

        print(
            "4 - Entrar no lobby"
        )

        print(
            "5 - Fazer depósito"
        )

        print(
            "6 - Fazer saque"
        )

        print(
            "7 - Fazer transferência"
        )

        print(
            "8 - Ver extrato"
        )

        print(
            "0 - Sair"
        )

        print(
            "================================"
        )

        opcao = input(
            "\nEscolha uma opção: "
        )

        if opcao == "1":

            cadastrar_cliente()

        elif opcao == "2":

            listar_clientes()

        elif opcao == "3":

            procurar_cliente()

        elif opcao == "4":

            entrar_lobby()

        elif opcao == "5":

            fazer_deposito()

        elif opcao == "6":

            fazer_saque()

        elif opcao == "7":

            fazer_transferencia()

        elif opcao == "8":

            mostrar_extrato()

        elif opcao == "0":

            print(
                "\nFA BANK encerrado. "
                "Até logo!"
            )

            break

        else:

            print(
                "\n❌ Opção inválida!"
            )


# ==========================================
# INICIAR SISTEMA
# ==========================================

menu()

