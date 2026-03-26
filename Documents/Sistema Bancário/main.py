from models.banco import Banco
from services.auth_service import AuthService
from services.banco_service import BancoService
from utils.logger import Logger

def menu(auth_service, banco_service):
    while True:
        usuario = auth_service.usuario_logado
        print(f"\nUsuario: {usuario.username} ({usuario.tipo})")
        print("1 - Criar conta")
        print("2 - Depositar")
        print("3 - Sacar")
        print("4 - Transferir")
        print("5 - Logout")
        opcao = input("Escolha: ")
        try:
            if opcao == "1":
                conta = banco_service.criar_conta(usuario)
                print("Conta criada:", conta.numero)
            elif opcao == "2":
                numero = int(input("Conta: "))
                valor = float(input("Valor: "))
                banco_service.depositar(numero, valor, usuario)
                print("Deposito realizado")
            elif opcao == "3":
                numero = int(input("Conta: "))
                valor = float(input("Valor: "))
                banco_service.sacar(numero, valor, usuario)
                print("Saque realizado")
            elif opcao == "4":
                origem = int(input("Origem: "))
                destino = int(input("Destino: "))
                valor = float(input("Valor: "))
                banco_service.transferir(origem, destino, valor, usuario)
                print("Transferencia realizada")
            elif opcao == "5":
                auth_service.logout()
                break
        except Exception as e:
            print("Erro:", e)

def main():
    banco = Banco()
    logger = Logger()
    auth_service = AuthService(banco, logger)
    banco_service = BancoService(banco, logger)
    while True:
        print("\n1 - Registrar\n2 - Login\n3 - Sair")
        opcao = input("Escolha: ")
        try:
            if opcao == "1":
                username = input("Usuario: ")
                senha = input("Senha: ")
                auth_service.registrar(username, senha)
                print("Usuario registrado com sucesso!")
            elif opcao == "2":
                username = input("Usuario: ")
                senha = input("Senha: ")
                auth_service.login(username, senha)
                menu(auth_service, banco_service)
            elif opcao == "3":
                break
        except Exception as e:
            print("Erro:", e)

if __name__ == "__main__":
    main()
