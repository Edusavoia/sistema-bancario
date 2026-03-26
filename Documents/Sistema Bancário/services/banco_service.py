class BancoService:

    def __init__(self, banco, logger):
        self.banco = banco
        self.logger = logger

    def _validar_usuario(self, usuario):
        if usuario is None:
            raise PermissionError("Usuario nao logado")

    def _validar_valor(self, valor):
        if valor <= 0:
            raise ValueError("Valor invalido")

    def _buscar_conta(self, numero):
        conta = self.banco.buscar_conta(numero)
        if not conta:
            raise ValueError("Conta nao encontrada")
        return conta

    def _validar_saldo(self, conta, valor):
        if conta.saldo < valor:
            raise ValueError("Saldo insuficiente")

    def criar_conta(self, usuario):
        self._validar_usuario(usuario)
        from models.conta import Conta
        numero = len(self.banco.contas) + 1
        conta = Conta(numero)
        self.banco.adicionar_conta(conta)
        return conta

    def depositar(self, numero, valor, usuario):
        self._validar_usuario(usuario)
        self._validar_valor(valor)
        self._buscar_conta(numero).depositar(valor)

    def sacar(self, numero, valor, usuario):
        self._validar_usuario(usuario)
        self._validar_valor(valor)
        conta = self._buscar_conta(numero)
        self._validar_saldo(conta, valor)
        conta.sacar(valor)

    def transferir(self, origem, destino, valor, usuario):
        self._validar_usuario(usuario)
        self._validar_valor(valor)
        if origem == destino:
            raise ValueError("Contas iguais")
        conta_origem = self._buscar_conta(origem)
        conta_destino = self._buscar_conta(destino)
        self._validar_saldo(conta_origem, valor)
        conta_origem.sacar(valor)
        conta_destino.depositar(valor)