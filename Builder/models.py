""" 
Builder:
Padrão de projeto Criacional
"""

# models.py
class Notebook():
    def __init__(self):
        self.ram = "8 GB"
        self.gpu = None
        self.cpu = "Intel"
        self.ssd = "240 GB"
        self.sistema = None
        self.valor = 1_000

# builder.py
class NoteBuilder():
    """ Constroi objetos da classe Notebook """
    def __init__(self):
        self.note = Notebook()
        
    def add_ram(self, ram: str):
        self.note.valor += 350
        self.note.ram = ram
        return self

    def add_gpu(self, gpu: str):
        self.note.valor += 800
        self.note.gpu = gpu
        return self
    
    def add_sdd(self, ssd: str):
        self.note.valor += 250
        self.note.ssd = ssd
        return self
    
    def add_cpu(self, ssd: str):
        self.note.valor += 700 # TODO: buscar valor do item
        self.note.ssd = ssd
        return self
    
    def add_sistema(self, sistema: str):
        self.note.valor += 100
        self.note.sistema = sistema
        return self

    def build(self) -> Notebook:
        return self.note        
        
    

# client.py
if __name__ == "__main__":
    notebook = (NoteBuilder()
                     .add_ram("32 GB")
                     .add_gpu("Nvidia 5050")
                     .add_sdd("2 TB")
                     .add_cpu("Intel core i9")
                     .add_sistema("Ubuntu")
                     .build()
                     )
    
    print(notebook.valor)
    print(notebook.__dict__)
    
    notebook = (NoteBuilder()
                     .add_sdd("1 TB")
                     .add_sistema("Windows")
                     .add_gpu("Nvidia 3050")
                     .add_cpu("Intel core i3")
                     .add_ram("16 GB")
                     .build()
                     )
    


    print(notebook.valor)
    print(notebook.__dict__)