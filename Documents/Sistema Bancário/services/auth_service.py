class AuthService:

    def __init__(self, banco, logger):
        self.banco = banco
        self.logger = logger
        self.usuario_logado = None

    def registrar(self, username, senha, tipo="usuario"):
        if self.banco.buscar_usuario(username):
            raise ValueError("Usuario ja existe")
        from models.usuario import Usuario
        usuario = Usuario(username, senha, tipo)
        self.banco.adicionar_usuario(usuario)
        self.logger.info(f"Usuario registrado: {username}")

    def login(self, username, senha):
        usuario = self.banco.buscar_usuario(username)
        if not usuario or not usuario.verificar_senha(senha):
            raise ValueError("Credenciais invalidas")
        self.usuario_logado = usuario
        self.logger.info(f"Login: {username}")
        return usuario

    def logout(self):
        if self.usuario_logado:
            self.logger.info(f"Logout: {self.usuario_logado.username}")
        self.usuario_logado = None
