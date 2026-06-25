import tkinter as tk
import random

# -----------------------
# Dados do jogo
# -----------------------
numeros_disponiveis = list(range(1, 76))
random.shuffle(numeros_disponiveis)

historico = []


# -----------------------
# Sortear número
# -----------------------
def sortear():
    global numeros_disponiveis

    if not numeros_disponiveis:
        ultimo_numero.config(text="FIM")
        return

    numero = numeros_disponiveis.pop()
    historico.append(numero)

    ultimo_numero.config(text=str(numero))

    atualizar_historico()


# -----------------------
# Atualizar grade
# -----------------------
def atualizar_historico():

    for widget in frame_numeros.winfo_children():
        widget.destroy()

    colunas = 10

    for i, numero in enumerate(sorted(historico)):
        linha = i // colunas
        coluna = i % colunas

        lbl = tk.Label(
            frame_numeros,
            text=numero,
            width=4,
            height=2,
            bg="#3498db",
            fg="white",
            font=("Arial", 12, "bold"),
            relief="raised"
        )

        lbl.grid(row=linha, column=coluna, padx=3, pady=3)


# -----------------------
# Reiniciar
# -----------------------
def reiniciar():
    global numeros_disponiveis, historico

    numeros_disponiveis = list(range(1, 76))
    random.shuffle(numeros_disponiveis)

    historico = []

    ultimo_numero.config(text="0")

    for widget in frame_numeros.winfo_children():
        widget.destroy()


# -----------------------
# Janela
# -----------------------
janela = tk.Tk()
janela.title("BINGO")
janela.geometry("850x650")
janela.configure(bg="#1e272e")
janela.resizable(False, False)

# Título
titulo = tk.Label(
    janela,
    text="BINGO",
    font=("Arial", 30, "bold"),
    bg="#1e272e",
    fg="white"
)
titulo.pack(pady=10)

# Texto
texto = tk.Label(
    janela,
    text="Último número sorteado",
    font=("Arial", 16),
    bg="#1e272e",
    fg="white"
)
texto.pack()

# Número principal
ultimo_numero = tk.Label(
    janela,
    text="0",
    font=("Arial", 60, "bold"),
    bg="#f39c12",
    fg="white",
    width=4,
    height=1
)
ultimo_numero.pack(pady=15)

# Botões
frame_botoes = tk.Frame(janela, bg="#1e272e")
frame_botoes.pack()

btn_sortear = tk.Button(
    frame_botoes,
    text="Sortear",
    font=("Arial", 14, "bold"),
    bg="#27ae60",
    fg="white",
    width=15,
    command=sortear
)
btn_sortear.grid(row=0, column=0, padx=10)

btn_reiniciar = tk.Button(
    frame_botoes,
    text="Reiniciar",
    font=("Arial", 14, "bold"),
    bg="#c0392b",
    fg="white",
    width=15,
    command=reiniciar
)
btn_reiniciar.grid(row=0, column=1, padx=10)

# Título do histórico
tk.Label(
    janela,
    text="Números Sorteados",
    font=("Arial", 16, "bold"),
    bg="#1e272e",
    fg="white"
).pack(pady=20)

# Área dos números
frame_numeros = tk.Frame(
    janela,
    bg="#34495e",
    padx=10,
    pady=10
)
frame_numeros.pack(padx=20, pady=10, fill="both", expand=True)

janela.mainloop()