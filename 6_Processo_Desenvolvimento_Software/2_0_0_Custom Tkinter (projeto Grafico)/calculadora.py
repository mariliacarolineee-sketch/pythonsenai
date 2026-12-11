import customtkinter as ctk
from PIL import Image, ImageTk
import re
import os

def main(janela_pai=None):

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    # Se veio do menu principal, abre como Toplevel; se rodou sozinho, abre como CTk
    if janela_pai is not None:
        janela = ctk.CTkToplevel(janela_pai)
    else:
        janela = ctk.CTk()

    janela.geometry("320x535")
    janela.resizable(False, False)
    janela.title("Calculadora")
    janela.lift()
    janela.attributes("-topmost", True)
    janela.after(100, lambda: janela.attributes("-topmost", False))

    # --- CONFIGURAÇÃO DO LOGO ---
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_logo = os.path.join(diretorio_atual, "calculadora_logo.png")

    try:
        if caminho_logo.endswith(".ico"):
            janela.iconbitmap(caminho_logo)
        else:
            icone_janela = ImageTk.PhotoImage(Image.open(caminho_logo))
            janela.wm_iconphoto(False, icone_janela)
    except Exception as e:
        print(f"Aviso: Não foi possível carregar o ícone da janela: {e}")

    # --- FUNÇÕES DA CALCULADORA ---

    expressao = ""

    def clicar_botao(valor):
        nonlocal expressao
        expressao += str(valor)
        visor.delete(0, "end")
        visor.insert(0, expressao)

    def limpar_visor():
        nonlocal expressao
        expressao = ""
        visor.delete(0, "end")
        status_erro.configure(text="")

    def calcular_porcentagem():
        nonlocal expressao
        if not expressao:
            return
        try:
            match = re.search(r'(\d+\.?\d*)$', expressao)
            if match:
                numero_atual = float(match.group(1))
                inicio_numero = match.start(1)
                prefixo = expressao[:inicio_numero]

                if prefixo and prefixo[-1] in "+-":
                    base = float(eval(prefixo[:-1]))
                    valor_percentual = base * (numero_atual / 100)
                else:
                    valor_percentual = numero_atual / 100

                valor_str = f"{valor_percentual:g}"
                expressao = prefixo + valor_str
                visor.delete(0, "end")
                visor.insert(0, expressao)
                status_erro.configure(text="")
        except Exception:
            status_erro.configure(text="Erro ao calcular %", text_color="#FF5555")

    def calcular():
        nonlocal expressao
        if not expressao:
            return
        try:
            resultado = str(eval(expressao))
            visor.delete(0, "end")
            visor.insert(0, resultado)
            expressao = resultado
            status_erro.configure(text="")
        except Exception:
            status_erro.configure(text="Erro na operação!", text_color="#FF5555")
            expressao = ""

    # --- ELEMENTOS DA JANELA ---

    try:
        imagem_logo = ctk.CTkImage(
            light_image=Image.open(caminho_logo),
            dark_image=Image.open(caminho_logo),
            size=(28, 28)
        )
    except Exception:
        imagem_logo = None

    titulo = ctk.CTkLabel(
        janela,
        text=" Calculadora",
        image=imagem_logo,
        compound="left",
        font=("Roboto", 20, "bold")
    )
    titulo.pack(pady=(15, 5))

    visor = ctk.CTkEntry(
        janela,
        placeholder_text="0",
        width=280,
        height=55,
        font=("Roboto", 24, "bold"),
        justify="right"
    )
    visor.pack(pady=10)

    status_erro = ctk.CTkLabel(janela, text="", font=("Roboto", 12))
    status_erro.pack(pady=(0, 5))

    frame_botoes = ctk.CTkFrame(janela, fg_color="transparent")
    frame_botoes.pack(pady=5)

    botoes = [
        ("C", 0, 0), ("%", 0, 1), ("/", 0, 2), ("*", 0, 3),
        ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("-", 1, 3),
        ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("+", 2, 3),
        ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("=", 3, 3),
        ("0", 4, 0), (".", 4, 1)
    ]

    for texto, linha, coluna in botoes:
        cor_texto = "#FFFFFF"

        if texto == "=":
            acao = calcular
            cor = "#FF8C00"
            hover = "#FF8C00"
            cor_texto = "#000000"
        elif texto == "C":
            acao = limpar_visor
            cor = "#BA55D3"
            hover = "#9932CC"
        elif texto == "%":
            acao = calcular_porcentagem
            cor = "#1F6AA5"
            hover = "#144870"
        elif texto in ["/", "*", "-", "+"]:
            acao = lambda t=texto: clicar_botao(t)
            cor = "#1F6AA5"
            hover = "#144870"
        else:
            acao = lambda t=texto: clicar_botao(t)
            cor = "#333333"
            hover = "#4D4D4D"

        botao = ctk.CTkButton(
            frame_botoes,
            text=texto,
            width=62,
            height=55,
            font=("Roboto", 18, "bold"),
            fg_color=cor,
            hover_color=hover,
            text_color=cor_texto,
            command=acao
        )
        
        if texto == "=":
            botao.configure(height=118)
            botao.grid(row=linha, column=coluna, rowspan=2, padx=4, pady=4)
        elif texto == "0":
            botao.configure(width=132)
            botao.grid(row=linha, column=coluna, columnspan=2, padx=4, pady=4)
        elif texto == ".":
            botao.grid(row=linha, column=2, padx=4, pady=4)
        else:
            botao.grid(row=linha, column=coluna, padx=4, pady=4)

    # Só inicia mainloop se a calculadora foi aberta sozinha
    if janela_pai is None:
        janela.mainloop()

if __name__ == "__main__":
    main()