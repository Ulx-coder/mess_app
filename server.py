import socket
import threading

LISTEN_LIMIT = 10
active_client = []

PORT = 5060
HOST = '127.0.0.1'

def listen_for_messages(client, username):
    while True:
        try:
            message = client.recv(2048).decode("utf-8")
            if message:
                final_msg = username + " ** " + message
                send_messages_to_all(final_msg)
            else:
                print(f"The message sent from client {username} is empty")
                break
        except:
            break

def send_message_to_client(client, message):
    try:
        client.sendall(message.encode())
    except:
        client.close()

def send_messages_to_all(message):
    for user in active_client:
        send_message_to_client(user[1], message)

def client_handler(client):
    while True:
        username = client.recv(2048).decode('utf-8')
        if username:
            active_client.append((username, client))
            prompt_message = "SERVER **" + f"{username} has been added"
            send_messages_to_all(prompt_message)
            break
        else:
            print("Client username is empty")
    threading.Thread(target=listen_for_messages, args=(client, username,)).start()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server.bind((HOST, PORT))
        server.listen(LISTEN_LIMIT)
        print(f"[RUNNING] TCP Server listening on {HOST}:{PORT}...")
    except Exception as e:
        print(f"Unable to bind: {e}")
        return

    while True:
        client, address = server.accept()
        print(f"[CONNECTED] {address[0]}:{address[1]} joined.")
        threading.Thread(target=client_handler, args=(client,)).start()

if __name__ == '__main__':
    main()
