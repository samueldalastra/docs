from operacoes_bancarias import (
    criar_conta,
    depositar,
    sacar,
    consultar_saldo,
    somar_saldos_gerais,
    identificar_cliente_mais_rico,
    somar_saldos_em_lote,
    subtrair_saldos_em_lote,
    realizar_transferencia,
)

from banco_de_dados import carregar_contas_de_csv

import time

def verifica_escolha(opcoes: list[int]) -> int:
    """Verifica se a escolha do usuário é válida.

    Parameters
    ----------
    opcoes : list[int]
        Lista com as opções de números inteiros válidos.

    Returns
    -------
    int
        Número inteiro escolhido pelo usuário.
    """

    while True:

        escolha = input("\n>>> ").strip()

        try:
            escolha = int(escolha)

            if escolha in opcoes:
                return escolha

            else:
                time.sleep(0.8)
                print(f"\nERRO: Escolha entre {min(opcoes)} e {max(opcoes)}")

        except ValueError:
            time.sleep(0.8)
            print("\nERRO: A escolha deve ser um número")


def obter_nome_cliente() -> str:
    """Solicita e valida o nome do cliente

    Returns
    -------
    str
        String com o nome do cliente
    """

    while True:

        nome_cliente = input("Nome do cliente: ").strip()
        if nome_cliente and nome_cliente.replace(" ", "").isalpha():
            return nome_cliente
        else:
            time.sleep(0.8)
            print("ERRO: O nome deve ser composto apenas por letras e espaços.")


def obter_numero_conta() -> str:
    """Solicita e valida o número da conta

    Returns
    -------
    str
        Uma string com o número do cliente no formato "0000".
    """

    while True:
        numero_inserido = input(">>> ").strip()

        if not numero_inserido.isnumeric():
            time.sleep(0.8)
            print("ERRO: Deve ser apenas números.")
            continue

        if len(numero_inserido) > 4:
            time.sleep(0.8)
            print("ERRO: O número da conta deve ter no máximo 4 dígitos.")
            continue

        return numero_inserido.zfill(4)


def obter_valor() -> float:
    """Verifica e formara o input do usuário de um valor monetário para realizar operações financeiras.

    Returns
    -------
    float
        Retorna o valor formatado nos padrões de Python.
    """
    while True:
        valor = input("R$ ").strip().replace(",", ".").replace(" ", "")

        try:
            return float(valor)
        except ValueError:
            time.sleep(0.8)
            print("Erro: Deve ser apenas números")


def obter_operacoes_em_lote(tipo_operacao: str) -> dict[str, float]:
    """
    Solicita ao usuário uma lista de operações em lote no formato {numero_conta: valor}.

    Parameters
    ----------
    tipo_operacao : str
        Tipo de operação: "deposito" ou "saque".

    Returns
    -------
    dict[str, float]
        Dicionário com número da conta (0000) e valor (float).
    """
    operacoes = {}

    if tipo_operacao == "deposito":
        time.sleep(0.8)
        print("\nDigite os depósitos em lote.")
    elif tipo_operacao == "saque":
        time.sleep(0.8)
        print("\nDigite os saques em lote.")
    else:
        raise ValueError('Tipo de operação inválido. Use "deposito" ou "saque".')

    print('Digite "fim" quando terminar.')

    while True:
        print("\nInsira o número da conta (ou 'fim'):")
        numero_inserido = input(">>> ").strip()

        if numero_inserido.lower() == "fim":
            break

        if numero_inserido.isnumeric() and len(numero_inserido) <= 4:
            numero_conta = numero_inserido.zfill(4)
        else:
            print("ERRO: Conta inválida.")
            continue

        if tipo_operacao == "deposito":
            print("\nInsira o valor a ser depositado:")
        else:
            print("\nInsira o valor a ser retirado:")

        valor = obter_valor()

        operacoes[numero_conta] = valor

    return operacoes


def modo_gerente() -> None:
    """Entra no modo de gerente."""
    while True:
        print("\nEscolha uma operação:")
        print("1 - Verificar saldo total do banco")
        print("2 - Identificar cliente mais rico")
        print("3 - Adicionar fundos em lote")
        print("4 - Debitar fundos em lote")
        print("5 - Abrir uma nova conta no banco")
        print("6 - Voltar ao menu principal")

        escolha = verifica_escolha([1, 2, 3, 4, 5, 6])

        if escolha == 1:
            saldo_total = somar_saldos_gerais()
            print(f"O saldo total do banco é: R$ {saldo_total}")

        if escolha == 2:
            cliente_mais_rico = identificar_cliente_mais_rico()
            print(
                f"O cliente mais rico é: {cliente_mais_rico["cliente"]}, com um saldo de: R$ {cliente_mais_rico["saldo"]}"
            )

        if escolha == 3:
            operacoes = obter_operacoes_em_lote("deposito")
            resultado = somar_saldos_em_lote(**operacoes)
            print(f"{resultado} conta(s) atualizada(s) com sucesso.")

        if escolha == 4:
            operacoes = obter_operacoes_em_lote("saque")
            resultado = subtrair_saldos_em_lote(**operacoes)
            print(f"{resultado} conta(s) atualizada(s) com sucesso.")

        if escolha == 5:
            print("Insira o número da conta")
            numero_conta = obter_numero_conta()
            nome_cliente = obter_nome_cliente()
            criar_conta(numero_conta, nome_cliente)
            pass

        if escolha == 6:
            break


def modo_cliente(numero_conta: str) -> None:
    """Entra no modo de cliente.

    Parameters
    ----------
    numero_conta : str
        O número da conta do usuário que está utilizando.
    """

    while True:
        print("\nEscolha uma operação:")
        print("1 - Consultar meu saldo")
        print("2 - Realizar um depósito")
        print("3 - Realizar um saque")
        print("4 - Realizar uma transferência")
        print("5 - Voltar ao menu principal")

        escolha = verifica_escolha([1, 2, 3, 4, 5])

        if escolha == 1:
            saldo = consultar_saldo(numero_conta)
            print(f"Seu saldo é: R$ {saldo}.")

        if escolha == 2:
            print("Insira o valor a ser depositado:")
            valor = obter_valor()

            resultado = depositar(numero_conta, valor)
            print("\n", resultado[1])

        if escolha == 3:
            print("Insira o valor a ser sacado:")
            valor = obter_valor()

            resultado = sacar(numero_conta, valor)
            print("\n", resultado[1])

        if escolha == 4:
            print("Insira o número da conta de destino:")
            conta_destino = obter_numero_conta()

            print("Insira o valor a ser transferido:")
            valor = obter_valor()

            resultado = realizar_transferencia(numero_conta, conta_destino, valor)
            print("\n", resultado[1])

        if escolha == 5:
            break


print("\nBem-vindo ao Banco Digital!")
while True:
    print("\nEscolha o modo de operação:")
    print("1 - Operações de Gerente")
    print("2 - Operações de Cliente")
    print("3 - Sair")

    escolha = verifica_escolha([1, 2, 3])

    if escolha == 1:
        modo_gerente()

    elif escolha == 2:
        contas = carregar_contas_de_csv()

        print("Insira o número da sua conta")
        numero_conta = obter_numero_conta()

        if numero_conta not in contas.keys():
            print("Erro: Contas inexistente.")
            continue

        modo_cliente(numero_conta)

    else:
        print("Até mais!")
        break