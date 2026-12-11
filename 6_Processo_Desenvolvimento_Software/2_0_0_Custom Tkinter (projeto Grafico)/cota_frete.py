import os
import customtkinter as ctk
from PIL import Image


def main(janela_pai=None):
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    # Se veio do menu principal, abre como Toplevel; se rodou sozinho, abre como CTk
    if janela_pai is not None:
        janela = ctk.CTkToplevel(janela_pai)
    else:
        janela = ctk.CTk()

    # Posiciona a janela um pouco à esquerda (+60+20) para caber a calculadora ao lado
    janela.geometry("820x900+60+20")
    janela.resizable(False, False)
    janela.title("Cotação de Frete")
    janela.lift()
    janela.attributes("-topmost", True)
    janela.after(100, lambda: janela.attributes("-topmost", False))

    # Dados dos aeroportos e distâncias
    AEROPORTOS = {
        1: ("CONGONHAS/SP", 102),
        2: ("GUARULHOS/SP", 112),
        3: ("CAMPO DE MARTE/SP", 98),
        4: ("PINTO MARTINS/CE", 2922),
        5: ("EDUARDO GOMES/AM", 6294),
    }

    def calcular():
        opcao_destino = radio_var.get()
        if opcao_destino == 0:
            lbl_resultado.configure(text="Selecione um aeroporto de destino!", text_color="#FF4500")
            return

        try:
            x = float(largura.get().replace(",", "."))
            y = float(altura.get().replace(",", "."))
            z = float(prof.get().replace(",", "."))
            w = float(peso.get().replace(",", "."))

            if x <= 0 or y <= 0 or z <= 0 or w <= 0:
                lbl_resultado.configure(text="Digite valores maiores que zero!", text_color="#FF4500")
                return
        except ValueError:
            lbl_resultado.configure(text="Preencha todas as dimensões e o peso corretamente!", text_color="#FF4500")
            return

        aeroporto, distancia = AEROPORTOS[opcao_destino]

        if emb_var.get() == 1:
            embalagem = "Caixa de Papelão"
            fator = 0.015
        else:
            embalagem = "Caixa Container"
            fator = 0.026

        # Fórmula do professor
        cubagem = y * x * z * 166.67
        peso_real = cubagem if cubagem >= w else w
        custo = peso_real * distancia * fator

        # Atualiza os textos na tela
        lbl_info.configure(
            text=f"Destino: {aeroporto} ({distancia} km)  |  Embalagem: {embalagem}  |  Peso considerado: {peso_real:.2f} kg"
        )
        lbl_resultado.configure(
            text=f"Valor do Frete: R$ {custo:,.2f}",
            text_color="#BA55D3"
        )

    def limpar():
        largura.delete(0, "end")
        altura.delete(0, "end")
        prof.delete(0, "end")
        peso.delete(0, "end")

        radio_var.set(0)
        emb_var.set(1)

        lbl_resultado.configure(
            text="Preencha os dados acima e clique em Calcular",
            text_color="#BA55D3"
        )
        lbl_info.configure(text="")
        largura.focus()

    # Título principal
    titulo = ctk.CTkLabel(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 28, "bold"), text_color="#FF8C00")
    titulo.pack(pady=(10, 5))

    # Imagem (usando caminho absoluto igual à sua calculadora)
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_img = os.path.join(diretorio_atual, "icon_ctfrete.png")
    try:
        imagem = ctk.CTkImage(dark_image=Image.open(caminho_img), size=(90, 90))
        visualizar = ctk.CTkLabel(janela, image=imagem, text="")
        visualizar.pack(pady=5)
    except Exception:
        pass

    # Frame principal
    frame = ctk.CTkFrame(janela)
    frame.pack(padx=20, pady=10, fill="x")

    # ------- 1. DESTINO (RadioButton) -------
    frame_radio_lb = ctk.CTkFrame(frame)
    frame_radio_lb.pack(padx=5, pady=5, fill="x")
    ctk.CTkLabel(frame_radio_lb, text="SELECIONE UM DESTINO", font=("Roboto", 15, "bold"), text_color="#6495ED").pack(pady=6)

    frame_radio = ctk.CTkFrame(frame, fg_color="transparent")
    frame_radio.pack(padx=5, pady=8, fill="x")

    radio_var = ctk.IntVar(value=0)
    destinos = [
        ("Congonhas-SP", 1),
        ("Guarulhos-SP", 2),
        ("Campo de Marte-SP", 3),
        ("Pinto Martins-CE", 4),
        ("Eduardo Gomes-AM", 5),
    ]

    for texto, valor in destinos:
        rb = ctk.CTkRadioButton(
            frame_radio,
            text=texto,
            variable=radio_var,
            value=valor,
            border_color="#FFA500",
            hover_color="#FF8C00",
        )
        rb.pack(side="left", expand=True, padx=5)

    # ------- 2. TIPO DE EMBALAGEM (RadioButton) -------
    frame_emb_lb = ctk.CTkFrame(frame)
    frame_emb_lb.pack(padx=5, pady=5, fill="x")
    ctk.CTkLabel(frame_emb_lb, text="TIPO DE EMBALAGEM", font=("Roboto", 15, "bold"), text_color="#6495ED").pack(pady=6)

    frame_emb = ctk.CTkFrame(frame, fg_color="transparent")
    frame_emb.pack(padx=5, pady=8, fill="x")

    emb_var = ctk.IntVar(value=1)
    ctk.CTkRadioButton(
        frame_emb, text="Caixa de Papelão (Fator 0.015)", variable=emb_var, value=1,
        border_color="#FFA500", hover_color="#FF8C00"
    ).pack(side="left", expand=True, padx=20)

    ctk.CTkRadioButton(
        frame_emb, text="Caixa Container (Fator 0.026)", variable=emb_var, value=2,
        border_color="#FFA500", hover_color="#FF8C00"
    ).pack(side="left", expand=True, padx=20)

    # ------- 3. DIMENSÕES (CTkEntry) -------
    frame_label_2 = ctk.CTkFrame(frame)
    frame_label_2.pack(padx=5, pady=8, fill="x")
    ctk.CTkLabel(frame_label_2, text="ESCOLHA AS DIMENSÕES", font=("Roboto", 15, "bold"), text_color="#6495ED").pack(pady=6)

    inputs_frame = ctk.CTkFrame(frame, fg_color="transparent")
    inputs_frame.pack(padx=5, pady=5, fill="x")

    # Largura
    campo_larg = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_larg.pack(side="left", expand=True, padx=5)
    ctk.CTkLabel(campo_larg, text="Digite a largura em MTS", font=("Arial", 13, "bold"), text_color="#BA55D3").pack(anchor="w", pady=(2, 5))
    largura = ctk.CTkEntry(campo_larg, placeholder_text="0.00", width=230, height=35)
    largura.pack()

    # Altura
    campo_alt = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_alt.pack(side="left", expand=True, padx=5)
    ctk.CTkLabel(campo_alt, text="Digite a altura em MTS", font=("Arial", 13, "bold"), text_color="#BA55D3").pack(anchor="w", pady=(2, 5))
    altura = ctk.CTkEntry(campo_alt, placeholder_text="0.00", width=230, height=35)
    altura.pack()

    # Profundidade
    campo_prof = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_prof.pack(side="left", expand=True, padx=5)
    ctk.CTkLabel(campo_prof, text="Digite a profundidade em MTS", font=("Arial", 13, "bold"), text_color="#BA55D3").pack(anchor="w", pady=(2, 5))
    prof = ctk.CTkEntry(campo_prof, placeholder_text="0.00", width=230, height=35)
    prof.pack()

    # ------- 4. PESO (CTkEntry) -------
    frame_peso = ctk.CTkFrame(frame)
    frame_peso.pack(padx=5, pady=8, fill="x")

    ctk.CTkLabel(frame_peso, text="Digite o Peso em KG", font=("Arial", 13, "bold"), text_color="#BA55D3").pack(pady=(5, 2))
    peso = ctk.CTkEntry(frame_peso, placeholder_text="0.00", justify="center", height=45, font=("Arial", 28, "bold"))
    peso.pack(fill="x", padx=15, pady=(0, 10))

    # ------- 5. BOTÕES CALCULAR E LIMPAR -------
    frame_botoes = ctk.CTkFrame(frame, fg_color="transparent")
    frame_botoes.pack(fill="x", padx=15, pady=10)

    btn_calcular = ctk.CTkButton(
        frame_botoes,
        text="CALCULAR FRETE",
        font=("Roboto", 16, "bold"),
        height=45,
        fg_color="#FF8C00",
        hover_color="#E07B00",
        command=calcular
    )
    btn_calcular.pack(side="left", expand=True, fill="x", padx=(0, 8))

    btn_limpar = ctk.CTkButton(
        frame_botoes,
        text="LIMPAR / NOVO CÁLCULO",
        font=("Roboto", 16, "bold"),
        text_color="#6495ED",
        height=45,
        fg_color="#4A4A4A",
        hover_color="#333333",
        command=limpar
    )
    btn_limpar.pack(side="left", expand=True, fill="x", padx=(8, 0))

    # ------- 6. RESULTADO -------
    frame_result = ctk.CTkFrame(frame)
    frame_result.pack(padx=5, pady=5, fill="x")

    lbl_resultado = ctk.CTkLabel(
        frame_result,
        text="Preencha os dados acima e clique em Calcular",
        font=("Roboto", 20, "bold"),
        text_color="#BA55D3"
    )
    lbl_resultado.pack(pady=10)

    frame_info = ctk.CTkFrame(frame)
    frame_info.pack(padx=5, pady=(0, 10), fill="x")

    lbl_info = ctk.CTkLabel(
        frame_info,
        text="",
        font=("Arial", 13, "bold"),
        text_color="#6495ED"
    )
    lbl_info.pack(pady=8)

    # Só inicia mainloop se a cotação foi aberta sozinha
    if janela_pai is None:
        janela.mainloop()


if __name__ == "__main__":
    main()