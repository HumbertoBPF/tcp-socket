from socket import socket, AF_INET, SOCK_STREAM

server_name = "localhost"
server_port = 12000

# AF_INET indicates that the underlying network is using IPv4
# SOCK_STREAM indicates this is a TCP socket
client_socket = socket(AF_INET, SOCK_STREAM)

# The connection must first be initiated before the packet exchange
client_socket.connect((server_name, server_port))

# Waits for a user provided input
sentence = input("Input lowercase sentence:")

# Sends a segment to the TCP server
client_socket.send(sentence.encode())

# Waits for the response from the server
modified_sentence = client_socket.recv(1024)

print("From the server:", modified_sentence.decode())
client_socket.close()
