import customtkinter as ctk
from constantes import *

janela = ctk.CTk()
ajustar_tela(janela, 500, 630)


def calcular():
    try:
        expressao = prompt.get()
        resultado = eval(expressao)
        prompt.delete(0, ctk.END)
        prompt.insert(ctk.END, str(resultado))
    except Exception:
        prompt.delete(0, ctk.END)
        atual = prompt.get()
        prompt.insert(ctk.END, atual[: -len(atual)])


def clicar_botao(valor):
    atual = prompt.get()
    prompt.delete(0, ctk.END)
    prompt.insert(ctk.END, atual + str(valor))


def apagar():
    atual = prompt.get()
    prompt.delete(0, ctk.END)
    prompt.insert(ctk.END, atual[:-1])


frame_prompt = ctk.CTkFrame(janela, fg_color="#212121")
frame_prompt.grid()
prompt = ctk.CTkEntry(
    frame_prompt,
    width=500,
    height=200,
    fg_color=COR_FUNDO,
    border_color=COR_FUNDO,
    font=("", 40),
    justify=ctk.RIGHT,
)
prompt.grid(column=3)

frame_botoes = ctk.CTkFrame(janela, fg_color="#212121")
frame_botoes.grid()
for tecla, (coluna, linha) in BOTOES.items():
    Button(
        frame_botoes,
        text=tecla,
        command=lambda b=tecla: clicar_botao(b) if b != "=" else calcular(),
    ).grid(column=coluna, row=linha, pady=1, padx=1)

Button(frame_botoes, text="←", command=apagar).grid(column=0, row=3, pady=1, padx=1)


janela.mainloop()
