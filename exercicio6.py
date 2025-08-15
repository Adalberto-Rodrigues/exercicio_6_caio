# Exercicio 1 professor Caio
palavras = []

for i in range(10):
    palavra = input(f"Digite a {i+1}ª palavra: ")
    palavras.append(palavra)

# Exibir a lista na ordem inversa
print("\nLista na ordem inversa:")
print(list(reversed(palavras)))  # ou palavras[::-1]

# Substituir palavras que começam com 'a' ou 'A' por ***
for i in range(len(palavras)):
    if palavras[i].lower().startswith("a"):
        palavras[i] = "*"

# Exibir a lista modificada
print("\nLista modificada:")
print(palavras)

# Exercicio 2 professor Caio
alunos = {}

for i in range(5):
    nome = input(f"Digite o nome do {i+1}º aluno: ")
    nota = float(input(f"Digite a nota de {nome}: "))
    alunos[nome] = nota

# Exibir nome e nota de cada aluno
print("\n--- Lista de Alunos e Notas ---")
for nome, nota in alunos.items():
    print(f"{nome}: {nota:.2f}")

# Calcular e exibir a média da turma
media = sum(alunos.values()) / len(alunos)
print(f"\nMédia da turma: {media:.2f}")

# Identificar o aluno com maior nota
aluno_maior_nota = max(alunos, key=alunos.get)
print(f"\nAluno com maior nota: {aluno_maior_nota} ({alunos[aluno_maior_nota]:.2f})")

# Exercicio 3 professor Caio

"""Listas(list)
Coleção ordenada de elementos mutável (pode ser alterada depois de criada).
identificamos como: Colchetes [], Pode conter: Qualquer tipo de dado (misturado se quiser).
Exemplo: frutas = ["maçã", "banana", "uva"]
Suas características:Mantém a ordem dos elementos, permite itens repetidose e são Ideais para qundo precisamos mudar algo.

Tupla(tuple)
Coleção ordenada de elementos imutável (não pode ser alterada depois de criada).
Identificamos como: Parênteses () (ou vírgulas sem parênteses em alguns casos), pode conter: Qualquer tipo de dado.
Exemplo: coordenadas = (10, 20)
Suas características: Mantém a ordem dos elementos, permite itens repetidos e são mais rápida e segura quando os dados não devem mudar.

Dicionário (dict)
Identificamos como: Chaves {} com pares chave: valor.
Exemplo:aluno = {"nome": "Maria", "idade": 20, "nota": 9.5}
Suas características: Acesso rápido por chave, chaves não podem se repetir, ideal para dados relacionados."""



# Exercicio 4 professor Caio

frutas = ("banana", "maçã", "uva", "laranja", "maçã", "melancia", "uva")
fruta_busca = input("Digite o nome de uma fruta: ").strip().lower()

# para que não dê problema em relação as letras maiúsculas/minúsculas
frutas_normalizadas = tuple(f.lower() for f in frutas)
quantidade = frutas_normalizadas.count(fruta_busca)

if quantidade > 0:
    indice = frutas_normalizadas.index(fruta_busca)
    print(f"A fruta '{fruta_busca}' aparece {quantidade} vez(es) na tupla.")
    print(f"Primeira ocorrência no índice: {indice}")
else:
    print(f"A fruta '{fruta_busca}' não foi encontrada na tupla.")

#FIM

