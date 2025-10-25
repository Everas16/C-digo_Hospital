import usuario as u

nome = input("Nome: ")
dataNasc = input("Data de Nascimento: ").strip()
dd = dataNasc[0:2]
mm = dataNasc[3:5]
aaaa = dataNasc[6:10]

data_formatada = "/".join([dd, mm, aaaa])
qntFilhos = int(input("Quantidade de filhos:"))
if (qntFilhos<0):
    raise Exception("quantidade filhos inválida!!")

user01 = u.Usuario(nome, data_formatada, qntFilhos)
user01.CadastrarUsuario()
user01.apresentar()

nomeBuscado = input("Pesquisar qual nome? ").strip()
dadosEncontrados = user01.ListarUsuario(nomeBuscado)
print(dadosEncontrados)
