import socket

s = socket.socket()
s.connect(('localhost', 8000))

while True:
    ip = input("Enter the website you want to ping: ")

    if ip.lower() == 'exit':
        break

    s.send(ip.encode())

    result = s.recv(4096).decode()
    print("\nPing Statistics:")
    print(result)

s.close()