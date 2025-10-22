from disciplina import Disciplina

class Aluno:
    def __init__ (self, nome_param, matricula, curso):
        self.nome = nome_param
        self.matricula = matricula
        self.curso = curso
        self.disciplinas = [] #lista de objetos do tipo Disciplina
        self.notas_por_disciplina = {} #dicionário -> {nome_disciplina: [notaX, notaY], [...

    def get_nome (self):
        return self.nome

    def matricular(self, disciplina: Disciplina):
        self.disciplinas.append(disciplina)
        self.notas_por_disciplina.setdefault(disciplina.nome, [])
        #setdefault -> cria um dicionário com o nome das matérias e as notas

    def adicionar_nota(self, disciplina: Disciplina, nota: float):
        self.notas_por_disciplina[disciplina.nome].append(nota)

    def exibir_boletim(self):
        #print(self.disciplinas)
        #print(self.notas_por_disciplina)
        print(f"Nome: {self.nome} | RM: {self.matricula} | Curso: {self.curso}")

        for disciplina in self.disciplinas:
            notas = self.notas_por_disciplina.get(disciplina.nome)
            print(f"Notas em {disciplina.nome}: {notas}")
            media_disciplina = self.media_por_disciplina(disciplina)
            print(f"Média do aluno em {disciplina.nome}: {media_disciplina}")

    #o metodo exibir_boletim chama a média por disciplina
    def media_por_disciplina (self, disciplina: Disciplina) -> float: #diz que o retorno é float
        notas = self.notas_por_disciplina.get(disciplina.nome)
        return sum(notas) / len(notas)

    #tentar fazer media geral
