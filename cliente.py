import socket
import threading
import time
from matriz import Matriz, carregar_env, enviar_dados, receber_dados


def executar_cliente():
    env = carregar_env()
    host = env.get("HOST", "127.0.0.1")
    port = int(env.get("PORT", 5000))
    tamanho = int(env.get("TAMANHO", 400))

    print(f"Gerando matrizes {tamanho}x{tamanho}...")
    matriz_a = Matriz.gerar(tamanho, tamanho)
    matriz_b = Matriz.gerar(tamanho, tamanho)

    inicio_seq = time.perf_counter()
    resultado_seq = matriz_a.multiplicar(matriz_b)
    tempo_seq = time.perf_counter() - inicio_seq
    print(f"Tempo sequencial (1 computador): {tempo_seq:.4f}s")

    metade_superior, metade_inferior = matriz_a.dividir()
    resultado_remoto = {}

    def tarefa_remota():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.connect((host, port))
            enviar_dados(sock, (metade_inferior, matriz_b))
            resultado_remoto["matriz"] = receber_dados(sock)

    print(f"Iniciando calculo distribuido (enviando metade para {host}:{port})...")
    inicio_dist = time.perf_counter()

    thread_rede = threading.Thread(target=tarefa_remota)
    thread_rede.start()

    resultado_local = metade_superior.multiplicar(matriz_b)
    thread_rede.join()

    resultado_dist = Matriz.juntar(resultado_local, resultado_remoto["matriz"])
    tempo_dist = time.perf_counter() - inicio_dist

    valido = resultado_seq.dados == resultado_dist.dados
    print(f"Tempo distribuido (2 computadores): {tempo_dist:.4f}s")
    print(f"Resultado validado: {valido}")


if __name__ == "__main__":
    executar_cliente()