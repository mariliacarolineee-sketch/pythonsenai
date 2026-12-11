import os
import customtkinter as ctk
import calculadora
import cota_frete


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()
    janela.geometry("400x450")
    janela.resizable(False, False)
    janela.title("Menu do Sistema")

    janela.protocol("WM_DELETE_WINDOW", lambda: fecha_tudo(janela))

    titulo = ctk.CTkLabel(janela, text="Cota Frete", font=("Roboto", 60, "bold"), text_color="#4752EB")
    titulo.pack(pady=15)

    subtitulo = ctk.CTkLabel(janela, text="Menu Principal", font=("Roboto", 30, "bold"), width=300, height=40)
    subtitulo.pack(pady=15)

    botao_frete = ctk.CTkButton(
        janela,
        text="COTAÇÃO DE FRETE",
        font=("Roboto", 15, "bold"),
        width=300,
        height=40,
        command=lambda: abre_cota_frete(janela)
    )
    botao_frete.pack(pady=20)

    botao_calc = ctk.CTkButton(
        janela,
        text="CALCULADORA",
        font=("Roboto", 15, "bold"),
        width=300,
        height=40,
        command=lambda: calculadora.main(janela)
    )
    botao_calc.pack(pady=20)

    botao_sair = ctk.CTkButton(
        janela,
        text="SAIR",
        font=("Roboto", 15, "bold"),
        fg_color="#FF8C00",
        width=300,
        height=40,
        command=lambda: fecha_tudo(janela)
    )
    botao_sair.pack(pady=20)

    janela.mainloop()


def fecha_tudo(janela):
    janela.after(150, lambda: os._exit(0))


def abre_cota_frete(janela):
    cota_frete.main(janela)


if __name__ == "__main__":
    main()