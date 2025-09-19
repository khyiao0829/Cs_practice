# server.py
import socket

s = socket.socket()
s.bind(("localhost", 5000))
s.listen(1)
print("서버 실행중...")

conn, addr = s.accept()
data = conn.recv(1024).decode()
print("받은 데이터:", data)
conn.sendall("메시지 잘 받음!".encode())
conn.close()

# client.py
import socket

c = socket.socket()
c.connect(("localhost", 5000))
c.sendall("안녕하세요".encode())
data = c.recv(1024).decode()
print("서버 응답:", data)
c.close()
