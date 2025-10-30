from abc import ABC, abstractmethod
from typing import final

class Transacao():
    def __init__(self):
        import uuid
        import datetime
        
        self.id = uuid.uuid4()
        # self.dtpagamento = datetime.date.today()

class Pagamento(ABC):
    def __init__(self):
        self.id = None
        self.valor = None
        # self.dtpagamento = None
    
    # 1 - Etapa concreta
    def validate(self, valor):
        """ Etapa 1 """
        assert valor > 0
        self.valor = valor
        return
    
    # 2 - Etapa concreta
    def create_transaction(self):
        """ Etapa 2 """
        self.id = Transacao().id
        # self.dtpagamento = Transacao().dtpagamento
    
    # 3 - Etapa abstrata
    @abstractmethod
    def pay(self): ...
    """ Etapa 3 """
        
    # 4 - Etapa concreta
    def generate_nfe(self):
        """ Etapa 4 """
        print(f"4 - Nota {self.id} gerada")
        
    @final
    def realizar_pagamento(self, valor):
        """ Método Template"""
        # 1. Validação
        self.validate(valor)
        print("1 - Validação de pagamento")
        
        # 2. Criar transação
        self.create_transaction()
        print("2 - Transação gerada!")

        # 3. Pagar
        self.pay()

        # 4. Gerar Nota Fiscal
        self.generate_nfe()


class Pix(Pagamento):
    def pay(self):
        print(f"3 - Pagamento realizado no valor {self.valor} (Pix)")
        
class Bitcoin(Pagamento):
    def pay(self):
        self.valor = self.valor * 0.9
        print(f"3 - Pagamento realizado no valor {self.valor} (Bitcoin)")
        
    def gerar_nota(self):
        print("4 - Não necessario")


# cliente
if __name__ == "__main__":
    pgto = Pix()
    bit = Bitcoin()
    pgto.realizar_pagamento(1000)
    print("="*60)
    bit.realizar_pagamento(20000) # Desconto de 10%