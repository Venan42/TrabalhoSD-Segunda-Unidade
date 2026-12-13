# TrabalhoSD - Segunda Unidade

Multiplicação de matrizes distribuída entre dois computadores via socket TCP.

* **Cliente**: gera as matrizes `A` e `B`, calcula `C = A x B` sozinho (tempo sequencial), depois divide `A` em duas metades, calcula `C1 = A1 x B` localmente e envia `A2` e `B` ao servidor. Por fim junta `C1` e `C2` e compara os tempos.
* **Servidor**: escuta em `0.0.0.0`, recebe `A2` e `B`, calcula `C2 = A2 x B` e devolve o resultado ao cliente.

As mensagens são enviadas com um cabeçalho de 4 bytes (tamanho) seguido dos dados serializados com `pickle`.

## Requisitos

* Python 3.8+ (sem dependências externas)
* Os dois computadores na mesma rede (Wi-Fi do laboratório ou roteador)

## Passo a passo

1. Clone o projeto nos dois computadores.

2. Em cada computador, crie o arquivo `.env` a partir do exemplo:

   ```bash
   cp .env.example .env
   ```

3. **No computador servidor**, descubra o IP na rede local:

   ```bash
   ip addr        # Linux
   ipconfig       # Windows
   ```

   e inicie o servidor:

   ```bash
   python3 servidor.py
   ```

   Se necessário, libere a porta (padrão `5000`) no firewall.

4. **No computador cliente**, edite o `.env` colocando o IP do servidor:

   ```
   HOST=192.168.0.X
   PORT=5000
   TAMANHO=500
   ```

   e execute:

   ```bash
   python3 cliente.py
   ```

5. O cliente exibirá o tempo sequencial, o tempo distribuído e se o resultado foi validado.

> Para testar em uma única máquina, mantenha `HOST=127.0.0.1` e rode `servidor.py` e `cliente.py` em terminais separados.

## Configuração (`.env`)

| Variável  | Descrição                                   | Padrão      |
|-----------|---------------------------------------------|-------------|
| `HOST`    | IP do servidor (usado pelo cliente)       | `127.0.0.1` |
| `PORT`    | Porta TCP                                   | `5000`      |
| `TAMANHO` | Dimensão das matrizes quadradas (N x N)     | `500`       |

Aumente `TAMANHO` para deixar o ganho da distribuição mais evidente (a multiplicação é feita em Python puro, sem numpy).
