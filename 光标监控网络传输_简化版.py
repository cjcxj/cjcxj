import logging
import threading
import socket

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class SimpleServer:
    def __init__(self, host='0.0.0.0', port=8080):
        self.host = host
        self.port = port
        self.clients = []

    def handle_client(self, client_socket):
        with client_socket:
            logging.info('Client connected: %s', client_socket.getpeername())
            while True:
                data = client_socket.recv(1024)
                if not data:
                    logging.info('Client disconnected: %s', client_socket.getpeername())
                    break
                logging.info('Received data: %s', data)
                # Here we would process the data
                client_socket.sendall(data)

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((self.host, self.port))
            server_socket.listen()
            logging.info('Server listening on %s:%d', self.host, self.port)
            try:
                while True:
                    client_socket, addr = server_socket.accept()
                    self.clients.append(client_socket)
                    threading.Thread(target=self.handle_client, args=(client_socket,)).start()
            except Exception as e:
                logging.error('Server error: %s', e)

if __name__ == '__main__':
    server = SimpleServer()
    server.start()