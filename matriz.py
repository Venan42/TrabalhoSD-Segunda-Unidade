import random
import struct
import pickle


class Matriz:
    def __init__(self, dados):
        self.dados = dados
        self.linhas = len(dados)
        self.colunas = len(dados[0]) if dados else 0

    @classmethod
    def gerar(cls, linhas, colunas):
        dados = [[random.randint(1, 10) for _ in range(colunas)] for _ in range(linhas)]
        return cls(dados)

    def dividir(self):
        meio = self.linhas // 2
        return Matriz(self.dados[:meio]), Matriz(self.dados[meio:])

    def multiplicar(self, outra):
        colunas_outra_t = list(zip(*outra.dados))
        resultado = [
            [sum(a * b for a, b in zip(linha_a, col_b)) for col_b in colunas_outra_t]
            for linha_a in self.dados
        ]
        return Matriz(resultado)

    @staticmethod
    def juntar(superior, inferior):
        return Matriz(superior.dados + inferior.dados)


def carregar_env(caminho=".env"):
    config = {}
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha and not linha.startswith("#") and "=" in linha:
                chave, valor = linha.split("=", 1)
                config[chave.strip()] = valor.strip()
    return config


def enviar_dados(sock, objeto):
    dados = pickle.dumps(objeto)
    cabecalho = struct.pack("!I", len(dados))
    sock.sendall(cabecalho + dados)


def receber_dados(sock):
    cabecalho = b""
    while len(cabecalho) < 4:
        pedaco = sock.recv(4 - len(cabecalho))
        if not pedaco:
            return None
        cabecalho += pedaco
    tamanho = struct.unpack("!I", cabecalho)[0]
    dados = b""
    while len(dados) < tamanho:
        pedaco = sock.recv(min(4096, tamanho - len(dados)))
        if not pedaco:
            break
        dados += pedaco
    return pickle.loads(dados)