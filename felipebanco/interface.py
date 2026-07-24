import customtkinter as ctk
import Banco
from tkinter import messagebox


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


janela = ctk.CTk()

janela.title("FA BANK")
janela.geometry("1200x700")
janela.resizable(False, False)


# =========================
# FUNÇÕES
# =========================
def cadastrar_tela():

    limpar_tela()

    titulo = ctk.CTkLabel(
        conteudo,
        text="Cadastro de Cliente - FA BANK",
        font=("Arial",30,"bold")
    )

    titulo.pack(pady=20)


    campos = {}


    nomes = [
        "Nome",
        "Sobrenome",
        "Telefone",
        "Email",
        "CEP",
        "Financiamento",
        "Saldo Inicial"
    ]


    for nome in nomes:

        entrada = ctk.CTkEntry(
            conteudo,
            placeholder_text=nome,
            width=350
        )

        entrada.pack(pady=5)

        campos[nome] = entrada



    def salvar():

        nome = campos["Nome"].get()
        sobrenome = campos["Sobrenome"].get()
        telefone = campos["Telefone"].get()
        email = campos["Email"].get()
        cep = campos["CEP"].get()


        try:

            financiamento = float(
                campos["Financiamento"].get()
            )

            saldo = float(
                campos["Saldo Inicial"].get()
            )


        except:

            mensagem.configure(
                text="❌ Digite valores corretos"
            )

            return



        cliente = {

            "nome": nome,

            "sobrenome": sobrenome,

            "telefone": telefone,

            "email": email,

            "cep": cep,

            "valor_financiamento": financiamento,

            "classe": Banco.classificar_cliente(financiamento),

            "saldo": saldo,

            "movimentacoes": []

        }


        Banco.clientes.append(cliente)


        mensagem.configure(
            text="✅ Cliente cadastrado!"
        )


        for campo in campos.values():

            campo.delete(0, "end")



    botao = ctk.CTkButton(
        conteudo,
        text="Salvar Cliente",
        width=250,
        height=40,
        command=salvar
    )

    botao.pack(pady=20)



    mensagem = ctk.CTkLabel(
        conteudo,
        text=""
    )

    mensagem.pack()

def tela_clientes():

    limpar_tela()

    titulo = ctk.CTkLabel(
        conteudo,
        text="Clientes - FA BANK",
        font=("Arial",30,"bold")
    )

    titulo.pack(pady=30)


    lista = ""

    for cliente in Banco.clientes:

        lista += (
            f"\nNome: {cliente['nome']} {cliente['sobrenome']}"
            f"\nClasse: {cliente['classe']}"
            f"\nSaldo: R$ {cliente['saldo']:.2f}"
            "\n----------------------\n"
        )


    texto = ctk.CTkLabel(
        conteudo,
        text=lista if lista else "Nenhum cliente cadastrado",
        font=("Arial",18)
    )

    texto.pack()


def dashboard():

    limpar_tela()

    total = len(Banco.clientes)

    titulo = ctk.CTkLabel(
        conteudo,
        text="Dashboard",
        font=("Arial",30,"bold")
    )

    titulo.pack(pady=30)


    info = ctk.CTkLabel(
        conteudo,
        text=f"""
Clientes cadastrados:
{total}

FA BANK
Sistema Bancário Python
""",
        font=("Arial",20)
    )

    info.pack()



def limpar_tela():

    for widget in conteudo.winfo_children():

        widget.destroy()



def sair():

    janela.destroy()

def deposito_tela():

    limpar_tela()

    titulo = ctk.CTkLabel(
        conteudo,
        text="Depósito - FA BANK",
        font=("Arial", 30, "bold")
    )
    titulo.pack(pady=20)

    entrada_nome = ctk.CTkEntry(
        conteudo,
        placeholder_text="Nome do cliente",
        width=350
    )
    entrada_nome.pack(pady=10)

    entrada_valor = ctk.CTkEntry(
        conteudo,
        placeholder_text="Valor do depósito",
        width=350
    )
    entrada_valor.pack(pady=10)

    mensagem = ctk.CTkLabel(
        conteudo,
        text=""
    )
    mensagem.pack(pady=15)

    def depositar():

        nome = entrada_nome.get().strip()

        cliente = Banco.encontrar_cliente(nome)

        if cliente is None:
            mensagem.configure(
                text="❌ Cliente não encontrado."
            )
            return

        try:
            valor = float(entrada_valor.get())

        except ValueError:
            mensagem.configure(
                text="❌ Digite um valor válido."
            )
            return

        if valor <= 0:
            mensagem.configure(
                text="❌ O valor deve ser maior que zero."
            )
            return

        cliente["saldo"] += valor

        cliente["movimentacoes"].append({
            "tipo": "Depósito",
            "valor": valor,
            "descricao": "Depósito realizado"
        })

        mensagem.configure(
            text=f"✅ Depósito realizado! Novo saldo: R$ {cliente['saldo']:.2f}"
        )

        entrada_nome.delete(0, "end")
        entrada_valor.delete(0, "end")

    botao = ctk.CTkButton(
        conteudo,
        text="Depositar",
        command=depositar,
        width=250,
        height=40
    )

    botao.pack(pady=15)

def saque_tela():

    limpar_tela()

    titulo = ctk.CTkLabel(
        conteudo,
        text="Saque - FA BANK",
        font=("Arial", 30, "bold")
    )

    titulo.pack(pady=20)


    nomes_clientes = [
        cliente["nome"] + " " + cliente["sobrenome"]
        for cliente in Banco.clientes
    ]


    combo_cliente = ctk.CTkComboBox(
    conteudo,
    values=nomes_clientes if nomes_clientes else ["Nenhum cliente"],
    width=350
)

    combo_cliente.pack(pady=10)



    entrada_valor = ctk.CTkEntry(
        conteudo,
        placeholder_text="Valor do saque",
        width=350
    )

    entrada_valor.pack(pady=10)



    mensagem = ctk.CTkLabel(
        conteudo,
        text=""
    )

    mensagem.pack(pady=15)



    def sacar():

        nome_completo = combo_cliente.get()

        if nome_completo == "":
            mensagem.configure(
                text="❌ Selecione um cliente."
            )
            return


        nome = nome_completo.split()[0]


        cliente = Banco.encontrar_cliente(nome)


        if cliente is None:

            mensagem.configure(
                text="❌ Cliente não encontrado."
            )

            return



        try:

            valor = float(
                entrada_valor.get()
            )


        except ValueError:

            mensagem.configure(
                text="❌ Digite um valor válido."
            )

            return



        if valor <= 0:

            mensagem.configure(
                text="❌ O valor deve ser maior que zero."
            )

            return



        if valor > cliente["saldo"]:

            mensagem.configure(
                text="❌ Saldo insuficiente."
            )

            return



        cliente["saldo"] -= valor


        cliente["movimentacoes"].append({

            "tipo": "Saque",

            "valor": valor,

            "descricao": "Saque realizado"

        })


        mensagem.configure(
            text=f"✅ Saque realizado! Saldo: R$ {cliente['saldo']:.2f}"
        )


        entrada_valor.delete(0,"end")



    botao = ctk.CTkButton(
        conteudo,
        text="Sacar",
        command=sacar,
        width=250,
        height=40
    )

    botao.pack(pady=15)
# =========================
# MENU LATERAL
# =========================


menu = ctk.CTkFrame(
    janela,
    width=250,
    corner_radius=0
)

menu.pack(
    side="left",
    fill="y"
)


conteudo = ctk.CTkFrame(janela)

conteudo.pack(
    side="right",
    fill="both",
    expand=True
)



logo = ctk.CTkLabel(
    menu,
    text="🏦 FA BANK",
    font=("Arial",28,"bold")
)

logo.pack(pady=40)


botoes = botoes = [

    ("👤 Cadastrar Cliente", cadastrar_tela),

    ("📋 Lista de Clientes", tela_clientes),

    ("💰 Depósito", deposito_tela),

    ("💸 Saque", saque_tela),

    ("📊 Dashboard", dashboard),

    ("🚪 Sair", sair)

]

for texto, comando in botoes:

    botao = ctk.CTkButton(
        menu,
        text=texto,
        width=200,
        height=40,
        command=comando
    )

    botao.pack(pady=10)



bem_vindo = ctk.CTkLabel(
    conteudo,
    text="Bem-vindo ao FA BANK",
    font=("Arial",30,"bold")
)

bem_vindo.pack(pady=80)



janela.mainloop()