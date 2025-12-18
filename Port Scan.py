import socket

ports = [21, 22, 23, 25, 53, 67, 68, 80, 110, 123, 143, 161, 162, 443, 3306, 8080]

for port in ports:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(0.1)
    code = client.connect_ex (("LOCALHOST", port))
    if code == 0:
        print(f"Port {port} is open")
    else:
        print(f"Port {port} is closed")
        client.close()





        