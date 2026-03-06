import socket
import pickle

def run_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #tcp ipv4
    
    server_ip = '127.0.0.1'
    port = 8000
    
    server.bind((server_ip, port))
    server.listen(5)  # Aceita até 5 conexões pendentes
    print(f"Escutando em {server_ip}:{port}")
    
    client_socket, client_address = server.accept() #cria o socket exclusivo pro cliente
    print(f"Aceitando conexão de {client_address[0]}:{client_address[1]}")
    
    while True:
        request = client_socket.recv(4096) #recebe os dados do cliente 
        if not request:
            break
        
        try:
            data = pickle.loads(request)  # Desserializa o objeto
            print(f"Recebido: {data}")
            
            if data.get("command") == "close":
                response = pickle.dumps({"status": "closed"})
                client_socket.send(response)
                break
            
            response = pickle.dumps({"status": "success", "message": "Dados recebidos"})
            client_socket.send(response)
        except Exception as e:
            print("Erro ao desserializar dados:", e)
            client_socket.send(pickle.dumps({"status": "error", "message": str(e)}))
    
    client_socket.close()
    server.close()
    print("Conexão fechada")

run_server()
