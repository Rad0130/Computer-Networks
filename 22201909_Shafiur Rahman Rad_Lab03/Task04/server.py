import socket

server_port=8080
format='utf-8'
buffer_for_length=16

hostname=socket.gethostname()
host_ip=socket.gethostbyname(hostname)
address=(host_ip, server_port)

#creating socket for the server
server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(address)
server.listen()
print("server is listening...")

while True:
    conn, add=server.accept()
    print("connected to:", add)

    connected=True
    while connected:
        message_length = conn.recv(buffer_for_length).decode(format)
        print("Upcomming massage length:", message_length)
        if message_length:
            message_length =int(message_length)
            message=conn.recv(message_length).decode(format)

            if message == "Disconnect":
                connected = False
                print("terminating connection with", add)
                conn.send("The sesson is terminated".encode(format))
                print("\n")

            else:
                if int(message)<=40:
                    salary=str(int(message)*200)
                    ts="Total salary: "+salary
                else:
                    salary=str(8000+(int(message)-40)*300)
                    ts="Total salary: "+salary
                conn.send(ts.encode(format))
    conn.close()