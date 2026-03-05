
# Data: 06/03/2026  Autor: André Alves de Almeida Filho  2º DS - A   RM: 25143

# Criação da Classe ALuno
class Aluno ():
    # Criação e inicialização dos Atributos
    def __init__(self, id_aluno, nome_aluno, nota_aluno, etapa_ensino):
        self.id_aluno = id_aluno
        self.nome_aluno = nome_aluno
        self.nota_aluno = nota_aluno
        self.etapa_ensino = etapa_ensino

# Criação do Primeiro Método
    def avaliar_desempenho(self):
        if self.nota_aluno >= 6.0:
            return f" O aluno {self.nome_aluno} está aprovado"
        else:
            return f" O aluno {self.nome_aluno} está reprovado"
# Criação do Segundo Método

    def serie_ensino(self):
        if self.etapa_ensino >= 5:
            return f" O aluno {self.nome_aluno} está matriculado no Ensino Fundamental."
        else:
            return f" O aluno {self.nome_aluno} está matriculado no Ensino Médio."


# Criação dos Objetos da Classe Aluno
Aluno1 = Aluno("25143", "André Alves", 7, 2)
Aluno2 = Aluno("25349", "Victor Hugo", 10, 2)
Aluno3 = Aluno("24719", "Renato Garcia", 5.5, 3)
Aluno4 = Aluno("2612", "Lucas Felippe", 5.5, 9)

# Exibição das informações contidas nos objetos
print()
print(Aluno1.avaliar_desempenho())
print(Aluno1.serie_ensino())
print()

print(Aluno2.avaliar_desempenho())
print(Aluno2.serie_ensino())
print()

print(Aluno3.avaliar_desempenho())
print(Aluno3.serie_ensino())
print()

print(Aluno4.avaliar_desempenho())
print(Aluno4.serie_ensino())
print()

