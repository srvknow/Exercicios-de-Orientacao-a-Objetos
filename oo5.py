

class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano

class Biblioteca:
    def __init__(self):
        self.__livros = []

    def adicionar_livro(self,livro):
        self.__livros.append(livro)
        print(f'Livro {livro.titulo} adicionado')
    
    def listar_titulos(self):
        print('Lista de livros adicionados:')
        for livro in self.__livros:
            print(livro.titulo)

L1 = Livro(0,0,0)
L2 = Livro(1,1,1)
E = Biblioteca()

E.adicionar_livro(L1)
E.adicionar_livro(L2)
E.listar_titulos()