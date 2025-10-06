import socket

# Client configuration
CLIENT_NAME = "Meghan Thee Stallion"
SERVER_HOST = '127.0.0.1'  # Server IP address
SERVER_PORT = 5500

def main():
    while True:
        try:
            user_number = int(input("Enter an integer between 1 and 100: "))
            if 1 <= user_number <= 100:
                break
            else:
                print("Error: Number must be between 1 and 100. Try again.")
        except ValueError:
            print("Error: Please enter a valid integer.")
    
    print(f"[CLIENT] You entered: {user_number}")

    # SOCK_STREAM uses TCP by default
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Connect to server
        print(f"[CLIENT] Connecting to server at {SERVER_HOST}:{SERVER_PORT}...")
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"[CLIENT] Connected to server successfully")
        
        client_name_bytes = CLIENT_NAME.encode('utf-8')
        client_name_length = len(client_name_bytes)
        
        # Send client name length
        client_socket.send(client_name_length.to_bytes(4, byteorder='big'))
        print(f"[CLIENT] Sent client name length: {client_name_length}")
        
        # Send client name string
        client_socket.send(client_name_bytes)
        print(f"[CLIENT] Sent client name: {CLIENT_NAME}")
        
        # Send client number using to_bytes (Has to be big endian)
        client_socket.send(user_number.to_bytes(4, byteorder='big'))
        print(f"[CLIENT] Sent client number: {user_number}")
        
        # Receive response from server
        print("[CLIENT] Waiting for server response...")
        
        # Receive server name length
        server_name_length_data = client_socket.recv(4)
        server_name_length = int.from_bytes(server_name_length_data, byteorder='big')
        
        # Receive server name string
        server_name = client_socket.recv(server_name_length).decode('utf-8')
        print(f"[CLIENT] Received server name: {server_name}")
        
        # Receive server number
        server_number_data = client_socket.recv(4)
        server_number = int.from_bytes(server_number_data, byteorder='big')
        print(f"[CLIENT] Received server number: {server_number}")
        
        # Calculate and display the sum
        total_sum = user_number + server_number
        
        print("\n" + "=" * 50)
        print("FINAL RESULTS")
        print("=" * 50)
        print(f"Client Name: {CLIENT_NAME}")
        print(f"Server Name: {server_name}")
        print(f"Client Number: {user_number}")
        print(f"Server Number: {server_number}")
        print(f"Sum: {total_sum}")
        print("=" * 50)
        
    except ConnectionRefusedError:
        print("[CLIENT] Error: Could not connect to server. Make sure the server is running.")
    except Exception as e:
        print(f"[CLIENT] Error: {e}")
    
    finally:
        # Close the socket
        client_socket.close()
        print("[CLIENT] Socket closed. Client terminated.")

if __name__ == "__main__":
    main()