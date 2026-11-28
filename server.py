import socket
import threading
import struct
from PIL import Image
import io
import cv2
import numpy as np
from pynput.keyboard import Listener as KeyboardListener
from pynput.mouse import Listener as MouseListener
def create_server():
  server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)#TCP
  server_socket.bind(("127.0.0.1",1337))
  server_socket.listen(5)
  print("Listening ")
  return server_socket

def accept_client(server_socket):
  client_socket,client_addr = server_socket.accept()
  print(f"connection established with {client_addr}")
  return client_socket

def recv_exact(sock, size):
    data = b""

    while len(data) < size:
      packet = sock.recv(size - len(data))
      data+=packet
    return data



def recive_screenshots(client_socket):

  while True:
    size = recv_exact(client_socket,4)
    frame_size = struct.unpack('>L',size)[0]#הגודל של התמונה
    
    data = recv_exact(client_sock,frame_size)
    
    image = Image.open(io.BytesIO(data)).convert("RGB")
    frame = cv2.cvtColor(np.array(image),cv2.COLOR_RGB2BGR)
    cv2.imshow('Remote screen', frame)
    cv2.waitKey(1)
    
  
  



def keyboard_thread(client_sock):
  def send_keyboard_clicks(key):
    message = "keyboard,{0}\n".format(key.char)
    client_sock.sendall(message.encode())
    print("sent:",key)

  with KeyboardListener(on_press=send_keyboard_clicks) as listener:
    listener.join()

def mouse_thread(client_sock):
  def on_move(x,y):
    message = "move,{0},{1}\n".format(x,y)
    client_sock.sendall(message.encode())
    print("mouse move to ({0},{1})".format(x,y))

  def on_click(x,y,button,pressed):
    if pressed:
      message = "click,{0},{1},{2}\n".format(x,y,button)
      client_sock.sendall(message.encode())
      print("mouse clicked at ({0},{1}) with {2}".format(x,y,button))
  def on_scroll(x,y,dx,dy):
    message = "scroll,{0},{1},{2},{3}\n".format(x,y,dx,dy)
    client_sock.sendall(message.encode())
    print("mouse scrolled at ({0},{1})({2},{3})".format(x,y,dx,dy))
  with MouseListener(on_click= on_click , on_move= on_move , on_scroll= on_scroll) as listener:
    listener.join()




if __name__ == "__main__":
  server_sock = create_server()
  client_sock = accept_client(server_sock)

  thread_of_keyboard = threading.Thread(target= keyboard_thread , args=(client_sock,))
  thread_of_keyboard.start()
  
  thread_of_mouse = threading.Thread(target= mouse_thread , args=(client_sock,))
  thread_of_mouse.start()


  











