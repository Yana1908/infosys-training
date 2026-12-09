import socket

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = socket.gethostname()
    port = 12345

    server_socket.bind((host, port))
    server_socket.listen(1)

    print("Server is listening...")

    conn, addr = server_socket.accept()
    print("Connected by:", addr)

    message = conn.recv(1024).decode('utf-8')
    print("Message from client:", message)

    response = "Hello, Client! Message received."
    conn.send(response.encode('utf-8'))

    conn.close()
    server_socket.close()


if __name__ == "__main__":
    start_server()


import socket

def start_client():
    # Create a client socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Get the local machine name
    host = socket.gethostname()
    port = 12345

    # Connect to the server
    client_socket.connect((host, port))

    # Send a message to the server
    message = "Hello, Server!"
    client_socket.send(message.encode('utf-8'))

    # Receive a response from the server
    response = client_socket.recv(1024).decode('utf-8')
    print("Response from server:", response)

    # Close the connection
    client_socket.close()


# Start the client
if __name__ == "__main__":
    start_client()    