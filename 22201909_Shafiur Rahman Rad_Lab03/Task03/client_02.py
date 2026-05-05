import socket

server_port=8080
format='utf-8'
buffer_for_length=16


#create the server's address
hostname=socket.gethostname()
host_ip=socket.gethostbyname(hostname)
address=(host_ip, server_port)

#creating socket for the client
client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(address)

def messageToBeSent(message):
    message= message.encode(format)

    message_length =str(len(message)).encode(format)
    padding= b' ' * (buffer_for_length - len(message_length))
    message_length+=padding

    client.send(message_length)
    client.send(message)

    response=client.recv(2048).decode(format)
    print(response)


while True:
    message= input("Enter:")
    messageToBeSent(message)
    if message=="Disconnect":
        break

client.close()


#The client connects to server at the specified port and sends a message.
#The server is expected to respond with a confirmation message.
#The client then prints the server's response and closes the connections.


