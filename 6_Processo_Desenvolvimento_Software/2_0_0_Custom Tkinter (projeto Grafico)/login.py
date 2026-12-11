


#importando a biblioteca customtkinter definindo um ALIAS

import customtkinter as ctk
from PIL import Image
import menu_principal

def main():

    EMAIL= "senai@senai.com.br"
    SENHA= "123"


    def valida_login():
        email_digitado=email.get()
        senha_digitada= senha.get()

        if EMAIL== email_digitado and SENHA == senha_digitada:
            status_login.configure(text="Login efetuado com sucesso!!!", text_color="green", font=("Roboto", 15, "bold"))
            janela.destroy()
            menu_principal.main()
        else:
            status_login.configure(text="Login e/ ou senha incorretos!!", text_color="red", font=("Roboto", 15, "bold"))



    #Definir tema da aparencia da janela (light, dark ou system)
    ctk.set_appearance_mode("dark")

    #definindo a cor padrao dos elementos 
    ctk.set_default_color_theme("blue")

    #Criando a janela (interface grafica principal)
    janela = ctk.CTk()

    #definindo as dimensoes da janela em pixels
    janela.geometry("500x700") #400=L 300=A

    #bloqueia o maximizar da janela
    janela.resizable(False,False)

    #definindo o titulo da janela
    janela.title("Login do Sistema")

    #Aqui fica os elementos da janela

    #Inserindo meu primeiro titulo
    titulo = ctk.CTkLabel(janela,text="Bem Vindo ao Sistema!",font=("Roboto", 21, "bold"))
    titulo.pack(pady=40)

    #Carregando a imagem
    imagem=ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250,250))

    #inserindo a imagem na Janela
    visualizar= ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)


    #Criando input para o email
    email= ctk.CTkEntry(janela, placeholder_text="Digite seu email", width=300, height=40)
    email.pack(pady=10)

    #Criando input para o senha
    senha= ctk.CTkEntry(janela, placeholder_text="Digite seu senha", show="*", width=300, height=40)
    senha.pack(pady=10)

    #Criando o botao de logar
    botao= ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 15,"bold"), command=valida_login)
    botao.pack(pady=20)

    #Criando o campo que mostra o status de login
    status_login= ctk.CTkLabel(janela, text="")
    status_login.pack(pady=10)



    #Aqui acaba os elementos da janela

    #compilar o objeto da janela
    janela.mainloop()




