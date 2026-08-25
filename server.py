from socket import socket, AF_INET, SOCK_STREAM

server_port = 12000

# In TPC, server socket is the welcoming socket. It's responsible for establishing a TCP connection for the
# client - server communication
#
# AF_INET indicates that the underlying network is using IPv4
# SOCK_STREAM indicates this is a TCP socket
server_socket = socket(AF_INET, SOCK_STREAM)

# Assigns the port number to the socket
server_socket.bind(("", server_port))

# The parameter specifies the maximum number of queued connections
server_socket.listen(1)

print("The server is ready to receive")

while True:
    # The welcoming socket creates the TCP connection for server-client communication
    # This must happen before the packet exchange
    connection_socket, _ = server_socket.accept()

    # Get the message input by the user
    sentence = connection_socket.recv(1024).decode()

    # The server side uppercases the message sent by the client
    capitalized_sentence = sentence.upper()

    # There is no need to precise the client address (even though we can get it as the second response
    # value of accept()) since the connection socket maps it (it maps the tuple
    # (server_ip, server_port, client_ip, client_port))
    connection_socket.send(capitalized_sentence.encode())
    connection_socket.close()
