import socket
import threading
import io
import struct
import time
import pyautogui
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController
def create_client():
  client_socket = socket.socket()

  client_socket.connect(("127.0.0.1",1337))
  print ("connected")
  return client_socket

client_socket = create_client()

keyboard = KeyboardController()
mouse = MouseController()
def send_screenshot(client_socket):
  while True:
    screenshot = pyautogui.screenshot()
    frame_buffer = io.BytesIO()
    screenshot.save(frame_buffer,format="JPEG")
    frame_data = frame_buffer.getvalue()

    frame_size = len(frame_data)
    client_socket.sendall(struct.pack('>L',frame_size))

    client_socket.sendall(frame_data)

    time.sleep(0.1)







buffer = ""
while True:
  data = client_socket.recv(1024).decode()
  if not data:
    break
  
  buffer+=data
  while "\n" in buffer:
    message,buffer = buffer.split("\n",1)

    data = message.split(",")
    if data[0] == "keyboard":
      key = data[1]
      if key.startswith("key."):
        key = getattr(Key, key.split('.')[-1])
      keyboard.press(key)
      keyboard.release(key)
    elif data[0] == "move":
      x=int(data[1])
      y=int(data[2])
      mouse.position = (x,y)
    elif data[0] == "click":
      new_data = data[3]
      if button.startswith("Button."):
        button = getattr(Button, new_data.split('.')[-1])
      mouse.click(button)
    elif data[0] == "scroll":
      dx = int(data[3])
      dy = int(data[4])
      mouse.scroll(dx,dy)



  

  

    

