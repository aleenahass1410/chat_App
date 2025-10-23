import sys
import socket
import threading
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton, QLabel

class ChatClient(QWidget):
    def __init__(self):  # <-- fixed underscores
        super().__init__()  # <-- fixed underscores
        print("Initializing GUI...")
        self.setWindowTitle("PyQt Chat Client")
        self.setGeometry(200, 200, 400, 500)

        # Main layout
        self.layout = QVBoxLayout()

        # Label
        self.label = QLabel("Chat Window")
        self.layout.addWidget(self.label)

        # Message display area
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.layout.addWidget(self.chat_display)

        # Input box
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Type your message...")
        self.layout.addWidget(self.input_box)

        # Send button
        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.send_message)
        self.layout.addWidget(self.send_button)

        # Set layout
        self.setLayout(self.layout)

        # Initialize networking
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.nickname = "Client"
        try:
            self.client.connect(('127.0.0.1', 55555))
            print("Connected to server.")
            threading.Thread(target=self.receive_messages, daemon=True).start()
        except Exception as e:
            print(f"Connection error: {e}")
            self.chat_display.append("⚠ Could not connect to server.")

    def receive_messages(self):
        print("Receive thread started.")
        while True:
            try:
                message = self.client.recv(1024).decode('utf-8')
                if message:
                    self.chat_display.append(message)  # <-- fixed name
            except Exception as e:
                print(f"Receive error: {e}")
                self.client.close()
                break

    def send_message(self):
        message = self.input_box.text()
        if message.strip():
            full_message = f"{self.nickname}: {message}"
            self.client.send(full_message.encode('utf-8'))
            self.input_box.clear()

if __name__ == "__main__":
    print("Launching app...")
    app = QApplication(sys.argv)
    window = ChatClient()
    window.show()
    print("Running event loop...")
    sys.exit(app.exec_())