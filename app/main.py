import socket
import struct
import threading


from source.kafka_response import KafkaResponse

def handle_client(sock: socket.socket):
    try:
        while True:
            received = sock.recv(1024)
            
            if not received:
                break
        
            length, key, api, corr = struct.unpack(">ihhi", received[:12])
            response = KafkaResponse(request=received)
            errorcode = 0
            if api != 4:
                errorcode = 35
            
            sock.sendall(response.response)
    except Exception as e:
        print(e)

    finally:
        sock.close()

def main():
    print("Logs from your program will appear here!")

    # with open("/tmp/kraft-combined-logs/__cluster_metadata-0/00000000000000000000.log", 'rb') as file:
    #     print(file)

    server = socket.create_server(("localhost", 9092), reuse_port=True)
    while True:
        sock, addr = server.accept()  # wait for client
        client_thread = threading.Thread(target=handle_client, args=(sock,))
        client_thread.start()
        


if __name__ == "__main__":
    main()
