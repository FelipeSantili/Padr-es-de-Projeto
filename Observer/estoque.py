from abc import ABC, abstractmethod

class Observer(ABC): 
    """ Quem esta interessado em ser notificado """
    @abstractmethod
    def update(self): ...

class Subject(ABC):
    """ Aquele que notifica """
    @abstractmethod
    def subscribe(self, observer: Observer): ...
    @abstractmethod
    def cancel(self, observer: Observer): ...
    @abstractmethod
    def notify(self): ...

# Item fora do Estoque Nofitier (Listener)
class Estoque(Subject): 
    def __init__(self): 
        self.subscribers = [] # lista de inscritos (mantido como antes)
        # agora guarda item -> price (mantendo compatibilidade com "in")
        self.items = {}      # antes era lista; agora dict para suportar preço

    def subscribe(self, observer: Observer): 
        self.subscribers.append(observer)

    def cancel(self, observer: Observer):
        # comportamento original mantido
        try:
            self.subscribers.remove(observer)
        except ValueError:
            pass
    
    def notify(self):
        """ eh o disparo da notificacao """
        print("> notificando inscritos")
        for sub in self.subscribers:
            sub.update()

    def new_item(self, item: str, price: float | None = None):
        """ ocorrencia do evento de chegada de um item
            price é opcional; se informado será usado para filtros por preço.
        """
        # mantém a mensagem parecida com antes, agora com opção de preço
        if price is None:
            print(f"> {item} chegou no estoque")
        else:
            print(f"> {item} chegou no estoque com preço {price}")
        # registra item -> price (se já existia, atualiza o preço)
        self.items[item] = price
        self.notify()

class Cliente(Observer):
    def __init__(self, nome):
        self.nome = nome
        self.subject = None
        # campos novos (por default compatível com comportamento antigo)
        self.item = None
        self.price_threshold = None  # se setado, só notifica se preço <= threshold
        self.persistent = False      # se True, continua inscrito após notificação

    def add_item(self, item, subject: Subject, price_threshold: float | None = None, persistent: bool = False):
        """ inscricao para ser notificado sobre um produto
            price_threshold: opcional; só notifica se preço informado e <= threshold
            persistent: se True, continua recebendo notificações após ser avisado
        """
        self.item = item
        self.subject = subject
        self.price_threshold = price_threshold
        self.persistent = persistent
        self.subject.subscribe(self)  # self eh a instancia de um cliente

    def update(self):
        """ o que o cliente vai fazer com a notificacao recebida """
        # compatível com código antigo: verificar se o item está no estoque (dict keys suportam 'in')
        if self.item in self.subject.items:
            # pega preço atual (pode ser None)
            price = self.subject.items.get(self.item)
            # se o usuário definiu threshold, validar
            if self.price_threshold is not None:
                # se não há preço informado, não notificar (decisão de design)
                if price is None:
                    return
                # notificar só se preço <= threshold
                if price > self.price_threshold:
                    return
            # notificar
            if price is None:
                print(f"usuario {self.nome} notificado da chegada do item {self.item} (preço não informado)")
            else:
                print(f"usuario {self.nome} notificado da chegada do item {self.item} por R$ {price:.2f}")
            # comportamento original: caso deseja nao ser mais notificado:
            if not self.persistent:
                self.subject.cancel(self)
            
class Fornecedor(Observer):
    def __init__(self, nome):
        self.nome = nome
        self.subject = None
        # novos campos para persistência e filtro por preço
        self.item = None
        self.price_threshold = None
        self.persistent = False
    
    def add_item(self, item, subject: Subject, price_threshold: float | None = None, persistent: bool = False):
        """Fornecedor se inscreve para ser notificado quando seu produto chegar.
           Mantém compatibilidade com assinatura original (item + subject),
           adicionando price_threshold e persistent como opcionais.
        """
        self.item = item
        self.subject = subject
        self.price_threshold = price_threshold
        self.persistent = persistent
        self.subject.subscribe(self)
    
    def update(self):
        # mantém comportamento similar ao Cliente, considerando preço e persistência
        if self.item in self.subject.items:
            price = self.subject.items.get(self.item)
            if self.price_threshold is not None:
                if price is None:
                    return
                if price > self.price_threshold:
                    return
            if price is None:
                print(f"Estoque notificou a chegada do item {self.item} (preço não informado) - Fornecedor {self.nome}")
            else:
                print(f"Estoque notificou a chegada do item {self.item} por R$ {price:.2f} - Fornecedor {self.nome}")
            # caso deseja nao ser mais notificado:
            if not self.persistent:
                self.subject.cancel(self)


if __name__ == "__main__":
    estoque = Estoque()  # sujeito
    # maria = Cliente("Maria") # observador
    # maria se inscreve para receber informacoes sobre a chegada do item 
    # comportamento original preservado (não persistente, sem filtro de preço)
    # maria.add_item("Phone A2", estoque)   

    # joao = Cliente("Joao") # observador
    # joao quer ser notificado só se preço <= 1200 e quer continuar recebendo
    # joao.add_item("Phone A2", estoque, price_threshold=1200.0, persistent=True)

    fabio = Fornecedor("Fabio")
    # fornecedor quer ser notificado sempre que o produto dele chegar (persistente)
    fabio.add_item("Phone A2", estoque, persistent=True)

    estoque.new_item("Phone A2", price=1299.0) # Evento gatilho da notificacao
    estoque.new_item("Phone A2", price=1199.0) 
    # estoque.new_item("Phone A4") # ninguem inscrito
