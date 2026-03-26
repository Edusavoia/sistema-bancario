class Banco:

    def __init__(self):
        self.contas = []
        self.usuarios = []

    def adicionar_conta(self, conta):
        self.contas.append(conta)

    def buscar_conta(self, numero):
        for conta in self.contas:
            if conta.numero == numero:
                return conta
        return None

    def adicionar_usuario(self, usuario):
        self.usuarios.append(usuario)

    def buscar_usuario(self, username):
        for usuario in self.usuarios:
            if usuario.username == username:
                return usuario
        return None