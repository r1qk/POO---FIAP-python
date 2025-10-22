from aluno import Aluno
from disciplina import Disciplina

#criar aluno
rafael = Aluno("Rafael", "563567", "Ciência de Computação")

#criar disciplina
front = Disciplina("Front-end", "Prof. Alexandre Russi")
calculo = Disciplina("Cálculo", "Prof. Erick")

rafael.matricular(front)
rafael.matricular(calculo)

#Adicionar notas do aluno em cada disciplina
rafael.adicionar_nota(front, 2)
rafael.adicionar_nota(front, 9)
rafael.adicionar_nota(calculo, 10)
rafael.adicionar_nota(calculo, 5)

rafael.exibir_boletim()