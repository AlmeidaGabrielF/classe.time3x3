class Time3x3:
    """Representa um esporte livro com título, autor e ISBN."""
    def __init__(self, armador, ala, pivo):
        # O construtor inicializa os atributos do objeto.
        self.armador = armador
        self.ala = ala
        self.pivo = pivo

    def detalhes(self):
        """Retorna uma string formatada com as informações do livro."""
        #return f"Título: '{self.titulo}' | Autor: {self.autor} | ISBN: {self.isbn}" #podemos usar o return
        print(f"Armador: '{self.armador}' | Ala: {self.ala} | Pivo: {self.pivo}")

# --- PRÁTICA ---
TimeJP = Time3x3 ("Matheus", "Joao", "Lucas") #objeto 
TimeCG = Time3x3 ("Rafael", "Paulo Coelho", "Renato") #objeto
TimePB = Time3x3 ("tiago", "Lewis", "otavio")

print("--- estatisticas ---")
print(TimeJP.detalhes())
print(TimeCG.detalhes())
print(TimePB.detalhes())



#quando lidamos com métodos e funções eles sempre retornam algo e  no lugar de usar prints dentro deles,
# nós usamos o 'return' que no retornará o que colocamos no algoritmo