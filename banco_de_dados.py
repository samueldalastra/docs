import os
import csv


def carregar_contas_de_csv(
    caminho_arquivo: str = "contas.csv",
) -> dict:  # TODO Adicionar Docstring

    informacoes = []
    contas = {}

    if not os.path.exists(caminho_arquivo):
        return contas

    with open(caminho_arquivo) as fl:
        linhas = fl.readlines()

        for linha in linhas:
            linha = linha.removesuffix("\n")
            informacoes.append(linha)

        informacoes.remove(informacoes[0])

    if informacoes == [""]:
        return contas

    for cada_cliente in informacoes:
        numero_conta, cliente, saldo = cada_cliente.split(",")
        contas[numero_conta] = {"cliente": cliente, "saldo": float(saldo)}

    return contas


def salvar_contas_para_csv(
    caminho_arquivo: str, contas: dict
) -> None:  # TODO Adicionar Docstring

    with open(
        caminho_arquivo,
        "w",
        newline="",
    ) as fl:
        writer = csv.writer(fl)

        cabecalho = ["numero_conta", "cliente", "saldo"]
        writer.writerow(cabecalho)

        for (
            numero_conta,
            informacoes,
        ) in (
            contas.items()
        ):  # Transforma cada linha em uma lista para ser passada ao csv
            linha_atual = [numero_conta]
            linha_atual.extend(informacoes.values())

            writer.writerow(linha_atual)