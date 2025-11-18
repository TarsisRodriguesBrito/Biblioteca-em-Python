# Importando bibliotecas
import matplotlib.pyplot as plt

# -------------------------------
# Classe Livro
# -------------------------------
class Livro:
    def __init__(self, titulo, autor, ano_publicacao, genero, quantidade):
        self.titulo = titulo.strip()      # Remove espaços extras
        self.autor = autor.strip()
        self.ano_publicacao = ano_publicacao
        self.genero = genero.strip()
        self.quantidade = quantidade

    def __str__(self):
        return (f"Título: {self.titulo}\n"
                f"Gênero: {self.genero}\n"
                f"Autor: {self.autor}\n"
                f"Ano: {self.ano_publicacao}\n"
                f"Quantidade: {self.quantidade}\n")

# -------------------------------
# Listas principais
# -------------------------------
biblioteca = []
anos = []
generos = []

# -------------------------------
# Funções do sistema
# -------------------------------

def adicionar_livro(titulo, autor, ano_publicacao, genero, quantidade):
    novo_livro = Livro(titulo, autor, ano_publicacao, genero, quantidade)
    biblioteca.append(novo_livro)
    anos.append(ano_publicacao)
    generos.append(genero)
    print(f'O livro "{titulo}" foi adicionado à biblioteca.')

def listar_livros():
    if not biblioteca:
        print("A biblioteca está vazia.")
        return
    print("\nLivros na biblioteca:")
    for livro in biblioteca:
        print(livro)
    print("="*64)
    input("Pressione Enter para voltar ao menu...")

def buscar_livro(titulo):
    titulo = titulo.strip().lower()
    resultados = [livro for livro in biblioteca if titulo in livro.titulo.lower()]
    if resultados:
        print("\nLivros encontrados:")
        for livro in resultados:
            print(livro)
        print("="*64)
        input("Pressione Enter para voltar ao menu...")
    else:
        print("Nenhum livro foi encontrado.")

def mostrar_grafico():
    if not generos:
        print("Nenhum livro cadastrado ainda.")
        return
    generos_unicos = sorted(set(generos))
    contagem_por_generos = [generos.count(g) for g in generos_unicos]

    plt.bar(generos_unicos, contagem_por_generos, color="skyblue", edgecolor="black")
    plt.title("Número de Livros por Gênero")
    plt.xlabel("Gênero")
    plt.ylabel("Quantidade de Livros")
    plt.xticks(rotation=30)

    for i, valor in enumerate(contagem_por_generos):
        plt.text(i, valor, str(valor), ha="center", va="bottom")

    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()

def incluir_novos_livros():
    print("Adicione livros à biblioteca (digite 'sair' como título para encerrar)\n")
    while True:
        titulo = input("Título do livro: ").strip()
        if titulo.lower() == "sair":
            break
        autor = input("Autor do livro: ").strip()
        ano_publicacao = int(input("Ano de publicação: "))
        genero = input("Gênero do livro: ").strip()
        quantidade = int(input("Quantidade de exemplares: "))
        adicionar_livro(titulo, autor, ano_publicacao, genero, quantidade)

# -------------------------------
# Livros iniciais
# -------------------------------
livros_iniciais = [
    ("BTK Profile: Máscara Da Maldade", "Roy Wenzl", 2019, "True Crime", 10),
    ("Os 7 Maridos De Evelyn Hugo", "Taylor Jenkins Reid", 2017, "Romance", 15),
    ("É Assim Que Acaba", "Colleen Hoover", 2018, "Romance", 10),
    ("O Fabricante De Lágrimas", "Erin Doom", 2023, "Romance", 8),
    ("Vidas secas","Graciliano Ramos",2019, "Literatura brasileira", 50),
    ("A Arte Da Guerra", "Sun Tzu",2019, "Clássico", 7),
    ("Manual De Assassinato Para Boas Garotas: 1","Holly Jackson",2022, "Mistério", 32)
]

for titulo, autor, ano, genero, quantidade in livros_iniciais:
    adicionar_livro(titulo, autor, ano, genero, quantidade)

# -------------------------------
# Menu principal
# -------------------------------
def inicio():
    print("Bem-vindo à Biblioteca!\n")
    while True:
        print("\nMenu Principal")
        print("="*64)
        print("(0) Sair")
        print("(1) Adicionar um livro")
        print("(2) Listar livros")
        print("(3) Buscar um livro")
        print("(4) Ver gráfico por gênero")
        print("="*64)

        opcao = input("Escolha uma opção: ").strip()
        print()

        if opcao == "0":
            break
        elif opcao == "1":
            incluir_novos_livros()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            titulo_busca = input("Digite o título para buscar: ")
            buscar_livro(titulo_busca)
        elif opcao == "4":
            mostrar_grafico()
        else:
            print("Opção inválida. Escolha entre 0 e 4.")

    print("\nObrigado por usar a Biblioteca!")
    input("Pressione Enter para sair...")

# -------------------------------
# Executar programa
# -------------------------------
inicio()
