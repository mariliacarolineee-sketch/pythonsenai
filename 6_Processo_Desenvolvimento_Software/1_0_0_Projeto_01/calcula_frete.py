import mod_inputs
import mod_msg


def receber_opcao():
    while True:
        mod_msg.msg_valida_aeroporto()
        opcao = mod_inputs.recebe_int("Digite a opção desejada: ")
        if opcao in (0, 1, 2, 3, 4, 5):
            return opcao
        print("Opção inválida!!\n")


def escolhe_aeroporto(opcao):
    aeroporto = ["CONGONHAS/SP", "GUARULHOS/SP", "CAMPO DE MARTE/SP", "PINTO MARTINS/CE", "EDUARDO GOMES/AM"]
    return aeroporto[opcao - 1]


def escolhe_distancia(opcao):
    distancia = [102, 112, 98, 2922, 6294]
    return distancia[opcao - 1]


def escolhe_embalagem():
    while True:
        print("\n--- Tipo de Embalagem ---")
        print("1 - Caixa de Papelão")
        print("2 - Container")
        tipo = mod_inputs.recebe_int("Escolha a embalagem: ")
        if tipo in (1, 2):
            return tipo
        print("Opção de embalagem inválida!!\n")


def nome_embalagem(tipo):
    if tipo == 1:
        return "Caixa de Papelão"
    return "Container"


def calcular_frete(distancia, tipo):
    y = mod_inputs.recebe_float("Digite a Altura em metros (m): ")
    x = mod_inputs.recebe_float("Digite a Largura em metros (m): ")
    z = mod_inputs.recebe_float("Digite a Profundidade em metros (m): ")
    w = mod_inputs.recebe_float("Digite o Peso em Kg: ")

    if tipo == 1:
        fator = 0.015
    else:
        fator = 0.026

    cubagem = y * x * z * 166.67

    if cubagem >= w:
        peso_real = cubagem
    else:
        peso_real = w

    custo = peso_real * distancia * fator
    return round(custo, 2)


def main():
    while True:
        opcao = receber_opcao()
        if opcao == 0:
            break

        aeroporto = escolhe_aeroporto(opcao)
        distancia = escolhe_distancia(opcao)
        tipo = escolhe_embalagem()
        embalagem = nome_embalagem(tipo)
        valor_frete = calcular_frete(distancia, tipo)

        print(f"\nAeroporto de destino: {aeroporto}")
        print(f"Distância: {distancia} km")
        print(f"Embalagem: {embalagem}")
        print(f"Custo total do frete: R$ {valor_frete:,.2f}\n")
        break


if __name__ == "__main__":
    main()