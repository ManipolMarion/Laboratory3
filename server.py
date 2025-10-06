import socket
import struct

SERVER_NAME = "Server of Cardi B"
HOST = '127.0.0.1'
PORT = 5500 
SERVER_NUMBER = 42  #Server's integer

def main():
    # SOCK_STREAM uses TCP by default
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # OPTIONAL: Allow reuse of address to avoid "Address already in use" error
    # setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # Bind the socket to the address and port
        server_socket.bind((HOST, PORT))
        print(f"[SERVER] Socket bound to {HOST}:{PORT}")
        
        # Listen for incoming connections (max 1 queued connection)
        server_socket.listen(1)
        print(f"[SERVER] {SERVER_NAME} is listening for connections...")
        
        while True:
            # Accept a connection from a client
            client_socket, client_address = server_socket.accept()
            print(f"[SERVER] Connection established with {client_address}")
            
            try:
                # Receive the length of the client name 
                name_length_data = client_socket.recv(4)
                if not name_length_data:
                    print("[SERVER] No data received from client")
                    continue
                name_length = struct.unpack('!I', name_length_data)[0]
                
                # Receive the client name string
                client_name = client_socket.recv(name_length).decode('utf-8')
                print(f"[SERVER] Received client name: {client_name}")
                
                # Receive the client's integer 
                client_number_data = client_socket.recv(4)
                client_number = struct.unpack('!I', client_number_data)[0]
                print(f"[SERVER] Received client number: {client_number}")
                
                # Validatation
                if client_number < 1 or client_number > 100:
                    print(f"[SERVER] ERROR: Client number {client_number} is out of range (1-100)")
                    print("[SERVER] Terminating server due to invalid input...")
                    client_socket.close()
                    break
                
                # Calculate
                total_sum = client_number + SERVER_NUMBER
                print(f"[SERVER] Client Name: {client_name}")
                print(f"[SERVER] Server Name: {SERVER_NAME}")
                print(f"[SERVER] Client Number: {client_number}")
                print(f"[SERVER] Server Number: {SERVER_NUMBER}")
                print(f"[SERVER] Sum: {total_sum}")
                
                #Response message
                server_name_bytes = SERVER_NAME.encode('utf-8')
                server_name_length = len(server_name_bytes)
                client_socket.send(struct.pack('!I', server_name_length))
                
                # Send server name
                client_socket.send(server_name_bytes)
                
                # Send server number 
                client_socket.send(struct.pack('!I', SERVER_NUMBER))
                
                print(f"[SERVER] Response sent to client: {SERVER_NAME}, {SERVER_NUMBER}")
                
            except Exception as e:
                print(f"[SERVER] Error handling client: {e}")
            
            finally:
                # Close the client connection
                client_socket.close()
                print(f"[SERVER] Connection with {client_address} closed")
                print("-" * 50)
    
    except KeyboardInterrupt:
        print("\n[SERVER] Server interrupted by user")
    
    finally:
        # Close the server socket
        server_socket.close()
        print("[SERVER] Server socket closed. Server terminated.")

if __name__ == "__main__":
    main()