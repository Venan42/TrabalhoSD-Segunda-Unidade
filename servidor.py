import os
import socket
import time
from matriz import carregar_env, enviar_dados, receber_dados


def executar_servidor():
    env = carregar_env() if os.path.exists(".env") else {}
    port = int(env.get("PORT", 5000))

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind(("0.0.0.0", port))
        servidor.listen(1)
        print(f"Servidor escutando em 0.0.0.0:{port} (Ctrl+C para encerrar)...")

        while True:
            conexao, endereco = servidor.accept()
            with conexao:
                print(f"Conexao recebida do Mestre {endereco[0]}:{endereco[1]}")

                pacote = receber_dados(conexao)
                if pacote is None:
                    print("Conexao encerrada antes do envio dos dados.")
                    continue
                matriz_a2, matriz_b = pacote
                print(
                    f"Recebido A2 ({matriz_a2.linhas}x{matriz_a2.colunas}) "
                    f"e B ({matriz_b.linhas}x{matriz_b.colunas})"
                )

                inicio = time.perf_counter()
                matriz_c2 = matriz_a2.multiplicar(matriz_b)
                tempo = time.perf_counter() - inicio
                print(f"C2 = A2 x B calculada em {tempo:.4f}s")

                enviar_dados(conexao, matriz_c2)
                print("C2 enviada ao Mestre. Conexao encerrada.\n")


if __name__ == "__main__":
    try:
        executar_servidor()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
