from abc import ABC, abstractmethod


class BaseUser(ABC):
    def __init__(self, nome):
        self.nome = nome
        self.permissions = []

    @abstractmethod
    def permissoes(self):
        pass

class Usuario(BaseUser):
    def __init__(self, nome):
        super().__init__(nome)

    def permissoes(self):
        print(f"\n======== Permissões do Usuário {self.nome}: ========")
        for permission in self.permissions:
            print(f"- {permission}")
        
class Administrador(BaseUser):
    def __init__(self, nome):
        super().__init__(nome)
        
    def permissoes(self):
        print(f"\n======== Permissões do Administrador {self.nome}: ========")
        for permission in self.permissions:
            print(f"- {permission}")
            
class ConstrutorUsuario:
    def criar_user(self, nome, user_type):
        if user_type == 'Administrador':
            return Administrador(nome)
        elif user_type == 'Usuario':
            return Usuario(nome)
        else:
            raise ValueError("Tipo de usuário inválido")
        
class PermissionsBuilder():
    def __init__(self, nome, user_type):
        self.user = ConstrutorUsuario().criar_user(nome, user_type)
       
    def resetar_senha(self):
        self.user.permissions = []
        
    def remover_usuario(self):
        self.user.permissions.append('Permissão de remover usuários.')
        return self
    
    def editar_usuario(self):
        self.user.permissions.append('Permissão de editar usuários.')
        return self
    
    def cadastrar_empresa(self):
        self.user.permissions.append('Permissão de adicionar empresas.')
        return self
    
    def remover_empresa(self):
        self.user.permissions.append('Permissão de remover empresas.')
        return self
    
    def alterar_senhas(self):
        self.user.permissions.append('Permissão de alterar senha de outros usuários.')
        return self
    
    def resetar_propria_senha(self):
        self.user.permissions.append('Permissão de resetar própria senha.')
        return self
    
    def editar_propria_conta(self):
        self.user.permissions.append('Permissão de editar própria conta.')
        return self
    
    def build(self):
        return self.user
    
if __name__ == '__main__':
    admin = (PermissionsBuilder('Felipe', 'Administrador')
               .remover_usuario()
               .editar_usuario()
               .cadastrar_empresa()
               .remover_empresa()
               .alterar_senhas()
               .build())
    
    admin.permissoes()
    
    user = (PermissionsBuilder('Lucas', 'Usuario')
               .editar_propria_conta()
               .cadastrar_empresa()
               .resetar_propria_senha()
               .build())
    
    user.permissoes()