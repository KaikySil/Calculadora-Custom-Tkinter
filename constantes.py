import customtkinter as ctk

COR_FUNDO = "#212121"
COR_FUNDO_BOTAO = "#292929"
COR_FUNDO_BOTAO_HV = "#333333"
BOTOES = {
    7: (0, 0),
    8: (1, 0),
    9: (2, 0),
    "/": (3, 0),
    4: (0, 1),
    5: (1, 1),
    6: (2, 1),
    "*": (3, 1),
    1: (0, 2),
    2: (1, 2),
    3: (2, 2),
    "-": (3, 2),
    0: (1, 3),
    "=": (2, 3),
    "+": (3, 3),
}


def ajustar_tela(tela, width, height):
    tela.title("Calculadora")
    tela.grid_rowconfigure(0, weight=1)
    tela.grid_columnconfigure(0, weight=1)
    tela.config(bg="#212121")
    tela.iconbitmap(r"C:\Users\kaiky\Desktop\Calculadora\calculadora.ico")
    ws = tela.winfo_screenwidth()
    hs = tela.winfo_screenheight()

    x = (ws / 2) - (width / 2)
    y = (hs / 2) - (height / 2)
    return tela.geometry("%dx%d+%d+%d" % (width, height, x, y))


def Button(janela_pai, **kwargs):
    configuracoes = {
        "fg_color": COR_FUNDO_BOTAO,
        "font": ("", 20, "bold"),
        "hover_color": COR_FUNDO_BOTAO_HV,
        "cursor": "hand2",
        "corner_radius": 10,
        "width": 120,
        "height": 100,
    }
    configuracoes.update(kwargs)
    return ctk.CTkButton(janela_pai, **configuracoes)
