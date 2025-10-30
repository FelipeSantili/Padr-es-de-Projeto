from abc import ABC, abstractmethod

class LoginTemplate(ABC):
    def login(self, metodo):
        self.validate(metodo)
        self.logar(metodo)
        self.preferencias()
        self.redirecionar()
    
    @abstractmethod
    def validate(self, metodo):
        pass
    
    def logar(self, metodo):
        print(f"Salvando email do usuário autenticado via {metodo}")
    
    def preferencias(self):
        print("Carregando preferências do usuário")
    
    @abstractmethod
    def redirecionar(self):
        pass

class LoginFuncionario(LoginTemplate):
    def validate(self, metodo):
        print(f"Validando funcionário via {metodo}")
    
    def redirecionar(self):
        print("Redirecionando para o Dashboard\n")

class LoginCliente(LoginTemplate):
    def validate(self, metodo):
        print(f"Validando cliente via {metodo}")
    
    def redirecionar(self):
        print("Redirecionando para a página Home\n")

if __name__ == "__main__":
    print("========= Login Funcionário =========\n")
    funcionario = LoginFuncionario()
    funcionario.login("Google")
    
    print("========= Login Cliente =========\n")
    cliente = LoginCliente()
    cliente.login("Email")