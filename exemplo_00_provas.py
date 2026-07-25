"""
Resumo para estudar

Orientação a objetos

É uma forma de organizar o programa usando classes e objetos. Uma classe reúne propriedades e métodos relacionados.

Classe

É um molde usado para criar objetos.

python
class Professor:
    pass

Objeto

É algo criado a partir de uma classe.

python
professor = Professor()

Construtor

É o método `__init__`. Ele é executado automaticamente quando o objeto é criado e recebe seus dados iniciais.

python
def __init__(self, nome):
    self.nome = nome

`self`

Representa o próprio objeto que está sendo criado ou utilizado.

python
self.nome = nome

O primeiro `nome`, em `self.nome`, é a propriedade do objeto.

O segundo `nome` é o valor recebido pelo construtor.

Propriedades

São os dados guardados dentro do objeto.

python
self.nome
self.telefone
self.salario

Também podem ser chamadas de atributos.

Métodos

São funções criadas dentro de uma classe. Representam ações do objeto.

python
def apresentar_dados(self):
    print(self.nome)

Método com retorno

Utiliza `return` para devolver um valor.

python
def obter_nome(self):
    return self.nome

O valor pode ser guardado em uma variável:

python
nome = professor.obter_nome()

Método sem retorno

Realiza uma ação, mas não devolve um valor explicitamente.

python
def apresentar_dados(self):
    print(self.nome)

Herança

Acontece quando uma classe filha aproveita propriedades e métodos de uma classe pai.

python
class Professor(Pessoa):

Significa:

> Professor é uma Pessoa.

`super()`

É usado para acessar métodos da classe pai.

python
super().__init__(nome, telefone)

Nesse exemplo, chama o construtor de `Pessoa` para guardar o nome e o telefone.

Abstração

Uma classe abstrata cria regras para as classes filhas.

python
class Pessoa(ABC):

    @abstractmethod
    def apresentar_dados(self):
        pass

Toda classe que herdar de `Pessoa` será obrigada a criar o método `apresentar_dados`.

python
class Professor(Pessoa):

    def apresentar_dados(self):
        print("Dados do professor")

Composição

Acontece quando um objeto possui outro objeto.

python
class Curso:
    def __init__(self, nome, professor):
        self.nome = nome
        self.professor = professor

Nesse exemplo:

> Um Curso tem um Professor.

Resumo do código

text
Pessoa
├── É uma classe abstrata
├── Possui nome e telefone
├── Possui método com retorno
└── Obriga as classes filhas a criar apresentar_dados

Professor
├── Herda de Pessoa
├── Usa super() para enviar nome e telefone para Pessoa
├── Possui salário
└── Implementa apresentar_dados

Curso
├── Possui um nome
├── Recebe um objeto Professor
└── Usa composição

Frases curtas para memorizar

text
Classe é o molde.

Objeto é algo criado com o molde.

Construtor prepara o objeto.

Propriedades guardam informações.

Métodos representam ações.

Return devolve um valor.

Herança significa "é um".

Composição significa "tem um".

Abstração cria regras para as classes filhas.


Para memorizar herança e composição, guarde principalmente esta diferença: Professor é uma Pessoa; Curso tem um Professor.
"""
