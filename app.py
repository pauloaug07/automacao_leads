import os
import customtkinter as ctk
from tkinter import messagebox, filedialog

from automacao import executar_automacao



# Configuração da janela
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Consolidador de Leads")
app.geometry("600x450")
app.resizable(False, False)


# Lista que armazenará os arquivos escolhidos
arquivos_selecionados = []

# Função para selecionar planilhas
def selecionar_planilhas():
    global arquivos_selecionados
    arquivos = filedialog.askopenfilenames(
        title="Selecione as planilhas",
        filetypes=[("Arquivos Excel", "*.xlsx")]
    )

    if arquivos:
        arquivos_selecionados = list(arquivos)
        status.configure(state="normal")
        status.delete("1.0", "end")
        status.insert(
            "end",
            f"{len(arquivos_selecionados)} arquivos selecionados(s): \n\n"
        )

    for arquivo in arquivos_selecionados:
        status.insert("end", f"• {os.path.basename(arquivo)}\n")

    status.configure(state="disabled")


# Função do botão que inicia a automaçção
def iniciar_automacao():
    if not arquivos_selecionados:
        messagebox.showwarning(
            "Aviso",
            "Selecione pelo menos uma planilha."
        )
        return

    status.configure(state="normal")
    status.delete("1.0", "end")

    status.insert("end", "Iniciando automação...\n")
    app.update()

    try:
        caminho = executar_automacao(arquivos_selecionados)

        status.insert("end", "✔ Planilhas lidas com sucesso.\n")
        status.insert("end", "✔ Dados consolidados.\n")
        status.insert("end", "✔ Resumos gerados.\n")
        status.insert("end", "✔ Relatório salvo.\n")
        status.insert("end", "✔ Resumo do e-mail criado.\n\n")
        status.insert("end", "Processo concluído com sucesso!")
        status.insert("end", "\n\nArquivo gerado: Consolidado.xlsx")

        messagebox.showinfo(
            "Sucesso",
            f"Automação finalizada!\n\nArquivo salvo em:\n{caminho}"
        )

    except Exception as erro:
        messagebox.showerror(
            "Erro",
            str(erro)
        )

    status.configure(state="disabled")


# Configuração de componentes da interface
titulo = ctk.CTkLabel(
    app,
    text="Consolidador de Leads",
    font=("Arial", 24, "bold")
)
titulo.pack(pady=(20, 5))


descricao = ctk.CTkLabel(
    app,
    text="Clique no botão abaixo para executar a automação.",
    font=("Arial", 14)
)
descricao.pack()


botao_selecionar = ctk.CTkButton(
    app,
    text="Selecionar Planilhas",
    command=selecionar_planilhas,
    width=220,
    height=40
)
botao_selecionar.pack(pady=(20,10))


botao = ctk.CTkButton(
    app,
    text="Executar Automação",
    command=iniciar_automacao,
    width=220,
    height=40
)
botao.pack(pady=20)


status = ctk.CTkTextbox(
    app,
    width=520,
    height=180,
    font=("Consolas", 13)
)
status.pack(pady=10)

status.insert(
    "1.0",
    "Nenhuma planilha selecionada."
)
status.configure(state="disabled")


# Execução da aplicação
app.mainloop()