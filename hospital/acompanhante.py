class Acompanhante:
    acomp={}
    def __init__(self, nome, cpf, codigo):
        self.nome = nome
        self.cpf = cpf
        self.codigo = codigo    
      
    def CadastrarAcompanhante(self):
        self.acomp[self.nome] = {"cpf_acomp":self.cpf, "codigo_acomp":self.codigo}
    
    def ListarAcompanhante(self, nome):
        try:
            nomeEncontrado = self.acomp[nome]["cpf_acomp"]["codigo_acomp"]
        except (KeyError):
            print("Nome não encontrado")
        else:
            return nomeEncontrado
        finally:
            print("Operação concluída")