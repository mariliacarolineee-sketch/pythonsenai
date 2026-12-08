
import customtkinter as ctk

#Definir tema da aparencia da janela (light, dark ou system)
ctk.set_appearance_mode("dark")

#definindo a cor padrao dos elementos 
ctk.set_default_color_theme("blue")

#Criando a janela (interface grafica principal)
janela = ctk.CTk()

#definindo as dimensoes da janela em pixels
janela.geometry("400x450") #400=L 300=A

#bloqueia o maximizar da janela
janela.resizable(False,False)

#definindo o titulo da janela
janela.title("Menu do Sistema")

#Aqui fica os elementos da janela

#Inserindo meu primeiro titulo
titulo = ctk.CTkLabel(janela,text="Cota Frete",font=("Roboto", 60, "bold"), text_color="#4752EB")
titulo.pack(pady=15)

#inserindo o subtitulo
subtitulo = ctk.CTkLabel(janela,text="Menu Principal",font=("Roboto", 30, "bold"), width=300, height=40)
subtitulo.pack(pady=15)

#Criando o botao de frete
botao= ctk.CTkButton(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 15,"bold"), width=300, height=40)
botao.pack(pady=20)

#Criando o botao de calculadora
botao= ctk.CTkButton(janela, text="CALCULADORA", font=("Roboto", 15,"bold"), width=300, height=40)
botao.pack(pady=20)

#Criando o botao de sair
botao= ctk.CTkButton(janela, text="SAIR", font=("Roboto",15,"bold"), fg_color="#FF8C00", width=300, height=40)
botao.pack(pady=20)

#Aqui acaba os elementos da janela

#compilar o objeto da janela
janela.mainloop()
