import os
from datetime import datetime

try:
    from config import ENV
except ImportError:
    ENV = "DEV"

class Logger:

    def __init__(self, arquivo="data/log.txt"):
        self.arquivo = arquivo
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)

    def _deve_logar(self, nivel):
        if ENV == "DEV":
            return True
        if ENV == "PROD":
            return nivel in ["INFO", "WARNING", "ERROR"]

    def _escrever(self, nivel, mensagem):
        if not self._deve_logar(nivel):
            return
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        linha = f"[{nivel}] {data_hora} - {mensagem}\n"
        with open(self.arquivo, "a") as f:
            f.write(linha)

    def debug(self, mensagem):
        self._escrever("DEBUG", mensagem)

    def info(self, mensagem):
        self._escrever("INFO", mensagem)

    def warning(self, mensagem):
        self._escrever("WARNING", mensagem)

    def erro(self, mensagem):
        self._escrever("ERROR", mensagem)
