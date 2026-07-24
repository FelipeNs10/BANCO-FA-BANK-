import customtkinter as ctk

# ------------------------
# Configuração
# ------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("FA BANK")
janela.geometry("1200x700")
janela.resizable(False, False)

# ------------------------
# Menu lateral
# ------------------------

menu = ctk.CTkFrame(
    janela,
    width=250,
    corner_radius=0
)

menu.pack(side="left", fill="y")

# ------------------------
# Área principal
# ------------------------

conteudo = ctk.CTkFrame(janela)

conteudo.pack(side="right", fill="both", expand=True)

# ------------------------
# Logo
# ------------------------

logo = ctk.CTkLabel(
    menu,
    text="🏦 FA BANK",
    font=("Arial", 28, "bold")
)

logo.pack(pady=40)

# ------------------------
# Botões
# ------------------------

botoes = [
    "👤 Clientes",
    "💰 Depósito",
    "💸 Saque",
    "🔄 Transferência",
    "📄 Extrato",
    "📊 Dashboard",
    "⚙ Configurações",
    "🚪 Sair"
]

for texto in botoes:

    botao = ctk.CTkButton(
        menu,
        text=texto,
        width=200,
        height=40
    )

    botao.pack(pady=8)

# ------------------------
# Conteúdo Inicial
# ------------------------

titulo = ctk.CTkLabel(
    conteudo,
    text="Bem-vindo ao FA BANK",
    font=("Arial", 30, "bold")
)

titulo.pack(pady=80)

texto = ctk.CTkLabel(
    conteudo,
    text="Sistema Bancário desenvolvido em Python",
    font=("Arial", 18)
)

texto.pack()

janela.mainloop()