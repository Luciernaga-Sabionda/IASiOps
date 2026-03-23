# IMS Connector - Lungs Ingestion
import socket

def connect_ims(host, port):
    # Connection simulation
    try:
        sock = socket.socket()
        sock.connect((host, port))
        return sock
    except:
        return None

if __name__ == "__main__":
    conn = connect_ims('localhost', 8080)
    print("Connected" if conn else "Connection error")