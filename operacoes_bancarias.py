from banco_de_dados import salvar_contas_para_csv
from banco_de_dados import carregar_contas_de_csv




def criar_conta(numero_conta: str, nome_cliente: str) -> tuple[int, dict]:
    """ Deve criar uma conta nova, incluindo no csv. Note que essa conta deve começar com um saldo de 0 reais.

    Args:
        numero_conta (str): _description_
        nome_cliente (str): _description_

    Returns:
        Uma tupla com o numero da nova conta criada e o dicionário completo dela (ex: (0001, {"cliente": "Joao", "saldo": 0.00})).
    """
    contas = carregar_contas_de_csv("contas.csv")
    contas[numero_conta] = {"nome": nome_cliente, "saldo": 0.0}
    salvar_contas_para_csv("contas.csv", contas)
    return [numero_conta, contas[numero_conta]]
criar_conta("045", "Samuel")
# print(carregar_contas_de_csv("contas.csv"))







def depositar(numero_conta: str, valor: float) -> tuple[bool, str]:
    """Se a conta existir e o valor for positivo, adiciona o valor ao saldo.

    Args:
        numero_conta (str): _description_
        valor (float): _description_

    Returns:
        Uma tupla indicando sucesso/falha com uma mensagem apropriada (ex: (False, "Erro: conta inexistente.")).
    """

def sacar(numero_conta: str, valor: float) -> tuple[bool, str]:
    """Verifica se a conta existe, se o valor é positivo e se há saldo suficiente. Se tudo estiver OK, subtrai o valor do saldo.

    Args:
        numero_conta (str): _description_
        valor (float): _description_

    Returns:
        Uma tupla indicando sucesso/falha com uma mensagem apropriada (ex: (False, "Erro: saldo insuficiente.")).
    """
    pass

def consultar_saldo(numero_conta: str) -> float | None:
    """Procura pela conta no dicionário e retorna o saldo dela.

    Args:
        numero_conta (str): _description_

    Returns:
        O saldo (um float) se a conta existir, ou None se não existir.
    """
    pass


def somar_saldos_gerais( ) -> float:
    """Soma o saldo de todas as contas existentes no banco.

    Returns:
        O valor total (float) da soma de todos os saldos.
    """
    pass

def identificar_cliente_mais_rico( ) -> dict | None:
    """ Percorre todas as contas e identifica qual cliente possui o maior saldo.

    Returns:
        O dicionário completo da conta com o maior saldo (ex: {"cliente": "Carlos", "saldo": 5000.00}).
        Se não houver contas, retorna None.
    """
    pass

def somar_saldos_em_lote(**kwargs) -> int:
    """Soma valores aos saldos de múltiplas contas de uma vez. 
    As chaves dos kwargs serão os números das contas e os valores serão os montantes a serem adicionados.

    Returns:
        A quantidade de contas que foram atualizadas com sucesso. Contas inexistentes ou valores negativos devem ser ignorados.
    """
    pass

def subtrair_saldos_em_lote(**kwargs) -> int:
    """Subtrai valores dos saldos de múltiplas contas de uma vez. 
    Falha para uma conta específica se o saldo for insuficiente, mas continua para as outras.

    Returns:
        A quantidade de contas que tiveram o saldo removido com sucesso.
        Contas inexistentes, valores negativos ou tentativas de saque maiores que o saldo devem ser ignoradas.
    """
    pass

def realizar_transferencia(conta_origem: str, conta_destino: str, valor: float) -> tuple[bool, str]:
    """Realiza uma transferência entre duas contas. 
    Se não for possível realizar a operação, seja por falta de saldo ou pela outra conta não existir, o retorno deve indicar a falha.

    Args:
        conta_origem (str): _description_
        conta_destino (str): _description_
        valor (float): _description_

    Returns:
        Tupla (sucesso, mensagem). Ex: (True, "Transferência realizada com sucesso.") ou (False, "Saldo insuficiente").
    """