
import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = '127.0.0.1'
    port = 12345

    # Connect to server
    client_socket.connect((host, port))

    # Send message
    message = "Hello, Server!"
    client_socket.send(message.encode('utf-8'))

    # Receive response
    response = client_socket.recv(1024).decode('utf-8')
    print("Received from server:", response)

    # Close connection
    client_socket.close()


start_client()
