import requests

url_base = "https://api.franciscosensaulas.com"


def consultar_empresas():
    url = f"{url_base}/api/v1/empresa"

    response = requests.get(url)

    print(f"Status Code: {response.status_code}")

    empresas = response.json()

    for empresa in empresas:
        print("----------------------")
        print(f"ID: {empresa['id']}")
        print(f"Nome: {empresa['nome']}")
        print(f"CNPJ: {empresa['cnpj']}")

def consultar_empresa_por_id():

    id = 185

    url = f"{url_base}/api/v1/empresa/{id}"

    response = requests.get(url)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

def consultar_produtos():

    url = f"{url_base}/api/v1/empresa/produtos"

    response = requests.get(url)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

def consultar_produto_por_id():

    id = 33

    url = f"{url_base}/api/v1/empresa/produtos/{id}"

    response = requests.get(url)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

def cadastrar_empresa():

    url = f"{url_base}/api/v1/empresa"


    empresa = {
        "nome": "Empresa do Guilherme",
        "cnpj": "123456780020199"
    }

    response = requests.post(url, json=empresa)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

def cadastrar_produto():

    url = f"{url_base}/api/v1/empresa/produtos"

    produto = {
        "nome": "Notebook DG",
        "preco": 4500.99,
        "categoria": "Informática"
    }

    response = requests.post(url, json=produto)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

def editar_empresa():

    id = 209

    url = f"{url_base}/api/v1/empresa/{id}"

    empresa = {
        "nome": "Empresa Editada pelo Python",
        "cnpj": "98765432000188"
    }

    response = requests.put(url, json=empresa)

    print(f"Status Code: {response.status_code}")




consultar_empresas() 


































# requests.get(url)
# Faz uma requisição GET para uma API.

# response.status_code
# Retorna o código HTTP da resposta.

# response.text
# Retorna o conteúdo da resposta em formato de texto.

# f"{url_base}/api/v1/empresa"
# Concatena a URL base com o endpoint da API.

