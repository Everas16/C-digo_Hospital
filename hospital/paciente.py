class Paciente:
    pac={}
    def __init__(self, nome, dtNasc, cpf):
        self.nome = nome
        self.dtNasc = dtNasc
        self.cpf = cpf
                
    def CadastrarPaciente(self):
        self.pac[self.nome] = {"data_nasc":self.dtNasc, "cpf_paciente":self.cpf}
    
    def ListarPaciente(self, nome):
        try:
            nomeEncontrado = self.pac[nome]["data_nasc"]["cpf_paciente"]
        except (KeyError):
            print("Nome não encontrado")
        else:
            return nomeEncontrado
        finally:
            print("Operação concluída")