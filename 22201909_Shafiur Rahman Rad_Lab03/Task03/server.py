import socket
import threading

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

def serve_client(conn, add):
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
                vowels='aeiouAEIOU'
                count=0
                for i in message:
                    if i in vowels:
                        count+=1

                print(count)

                if count==0:
                    conn.send("Not enough vowels".encode(format))

                elif count<3:
                    conn.send("Enough vowels I guess".encode(format))
                
                else:
                    conn.send("“Too many vowels".encode(format))
                    
                print("\n")

    conn.close()

while True:
    conn, add=server.accept()
    thread=threading.Thread(target=serve_client, args=(conn, add))
    thread.start()
