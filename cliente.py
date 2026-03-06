import socket
import pickle

def run_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_ip = '127.0.0.1'
    server_port = 8000

    client.connect((server_ip, server_port))

    while True:
        msg = input("Digite a mensagem (ou 'close' para sair): ")
        data = {"command": msg, "data": {"info": "Exemplo de dicionário"}}
        
        client.send(pickle.dumps(data))  # Serializa e envia o dicionário

        response = pickle.loads(client.recv(4096))  # Recebe e desserializa a resposta

        if response.get("status") == "closed":
            break

        print(f"Resposta do servidor: {response}")

    client.close()
    print("Conexão fechada")

run_client()
