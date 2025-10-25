class Medico:
    med={}
    def __init__(self, nome, crm, especialidade):
        self.nome = nome
        self.crm = crm
        self.especialidade = especialidade                
     
    def CadastrarMedico(self):
        self.med[self.nome] = {"crm_medico":self.crm, "especialidade_medico":self.especialidade}
    
    def ListarMedico(self, nome):
        try:
            nomeEncontrado = self.med[nome]["especialidade_medico"]
        except (KeyError):
            print("Nome não encontrado")
        else:
            return nomeEncontrado
        finally:
            print("Operação concluída")