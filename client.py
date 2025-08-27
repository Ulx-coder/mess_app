import socket
import threading
import random

jurk = ["WETI BE THIS!","REDUCE THIS NON-SENSE","HAHAHA YOU THOUGHT IT WILL GO LOL!"]
PORT = 5060
HOST = '127.0.0.1'

def listen_for_messages(client):
  while 1:
    message = client.recv(2048).decode('utf-8')
    if message != '':
      username = message.split('**')[0]
      content = message.split('**')[1]
      
      print(f"[{username}] {content}")
    else:
      print("message empty")
      
# def  display_text():
#   message = input("Message: ")

def send_message_to_server(client):
   while 1:  
     i=0
     message = input("Message: ")
     while len(message) > 20 :
        while i<3:
          message = input(random.choice(jurk))
          print(f" {message}")
          print("Try again and see")
          i = i + 1
          message = input("Message: ")
        else: 
          while True:
                print(message)
     if message == '' :
         print(" empty message")
         exit(0)
     else:
         client.sendall(message.encode())
         break
      
  
def communicate_with_server(client):
  username = input("Enter the user name: ")
  
  if username != '':
    client.sendall(username.encode())
  else:
    print("User name cannot be empty")
    exit(0)
  threading.Thread(target=listen_for_messages, args=(client, )).start()

  
  send_message_to_server(client)
def main():
  client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  print(f"{HOST} {PORT}")
  try:
    client.connect(('127.0.0.1', 5060))
    print("successfully connected to server")
  except:
    print(f"unable to connect to server {HOST} {PORT}")
    
  communicate_with_server(client)
if __name__== '__main__':
  main()