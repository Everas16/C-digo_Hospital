class Usuario:
    dic={}
    def __init__(self, nome, dtNasc, filhos):
        self.nome = nome
        self.dtNasc = dtNasc
        self.filhos = filhos
        #self.dic={}
        
    def apresentar(self):
        print(f"Olá, meu nome é {self.nome} nasci em {self.dtNasc}, tenho {self.filhos} filho")
    
    def CadastrarUsuario(self):
        self.dic[self.nome] = {"data_nasc":self.dtNasc, "qntFilhos":self.filhos}
    
    def ListarUsuario(self, nome):
        try:
            nomeEncontrado = self.dic[nome]["data_nasc"]
        except (KeyError):
            print("Nome não encontrado")
        else:
            return nomeEncontrado
        finally:
            print("Operação concluída")
        