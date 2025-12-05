# 1) Código corrigido do Produto
print("=== EXEMPLO 1 - Produto ===")
class Produto:
    def __init__(self, codigo, nome):
        self.codigo = codigo
        self.nome = nome
    
    def __eq__(self, outro):
        return self.codigo == outro.codigo  # CORREÇÃO: Adicionado return

p1 = Produto(10, "Café")
p2 = Produto(10, "Café Premium")
print(f"p1 == p2: {p1 == p2}")  # Agora retorna True
print(f"Códigos iguais: {p1.codigo == p2.codigo}")
print(f"Nomes iguais: {p1.nome == p2.nome}")

# 2) Código corrigido da Pessoa
print("\n=== EXEMPLO 2 - Pessoa ===")
class Pessoa:
    def __init__(self, cpf):
        self.cpf = cpf
    
    def __eq__(self, outro):
        return self.cpf == outro.cpf  # CORREÇÃO: Substituído 'is' por '=='

p1 = Pessoa("999.9999.0000.00")
p2 = Pessoa("999.9999.0000.00")
print(f"p1 == p2: {p1 == p2}")  # Agora retorna True
print(f"Comparação com 'is': {p1.cpf is p2.cpf}")  # Isso pode ser False
print(f"Comparação com '==': {p1.cpf == p2.cpf}")  # Isso será True

# 3) Código corrigido do Livro
print("\n=== EXEMPLO 3 - Livro ===")
class Livro:
    def __init__(self, titulo, codigo):
        self.titulo = titulo
        self.codigo = codigo
    
    def __eq__(self, outro):  # CORREÇÃO: Adicionado parâmetro 'outro'
        return self.codigo == outro.codigo

l1 = Livro("Python", 1)
l2 = Livro("Python", 1)
print(f"l1 == l2: {l1 == l2}")  # Agora retorna True
print(f"Códigos iguais: {l1.codigo == l2.codigo}")
print(f"Títulos iguais: {l1.titulo == l2.titulo}")

# Exemplo adicional mostrando a diferença entre 'is' e '=='
print("\n=== DIFERENÇA ENTRE 'is' E '==' ===")
str1 = "texto"
str2 = "texto"
str3 = "text" + "o"  # Mesmo valor, objeto diferente

print(f"str1: {str1}, id: {id(str1)}")
print(f"str2: {str2}, id: {id(str2)}")
print(f"str3: {str3}, id: {id(str3)}")

print(f"\nstr1 == str2: {str1 == str2}")  # True - valores iguais
print(f"str1 is str2: {str1 is str2}")    # True (Python otimiza strings iguais)
print(f"str1 == str3: {str1 == str3}")    # True - valores iguais
print(f"str1 is str3: {str1 is str3}")    # True (devido à otimização do Python)

# Com listas fica mais claro a diferença
lista1 = [1, 2, 3]
lista2 = [1, 2, 3]
lista3 = lista1

print(f"\nlista1 == lista2: {lista1 == lista2}")  # True - conteúdos iguais
print(f"lista1 is lista2: {lista1 is lista2}")    # False - objetos diferentes
print(f"lista1 is lista3: {lista1 is lista3}")    # True - mesmo objeto