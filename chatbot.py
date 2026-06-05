import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QLineEdit,QPushButton,QGridLayout

from ai_bot import *

class MainWindow(QMainWindow):
    def __init__(self):
        
        super().__init__()
        
        self.setWindowTitle(" Diloow Chatbot ") 
        self.resize(600, 400) 
        self.container = QWidget()
        self.setStyleSheet(open("main.css","r").read())
        
        # Création des éléments de mon application 
        self.title = QLabel("Saisir ton message : ")
        
        self.message = QLineEdit()
        self.message_text = "nothing ..."
        self.response_message = QLabel(self.message_text)
        self.user_name = QLabel("User: ")
        self.bot_name = QLabel("dlw_bot: ")
        self.response_bot = "nothing ..."
        self.response = QLabel(self.response_bot)
        self.button_ok = QPushButton("envoie le message")
        self.response_message.setWordWrap(True) 
        self.response.setWordWrap(True)
        
        # Gestion graphique des divers éléments de la fenêtre
        self.layout = QGridLayout()
        self.layout.addWidget(self.title,0,0)
        self.layout.addWidget(self.message,0,1)
        self.layout.addWidget(self.user_name,1,0)
        self.layout.addWidget(self.response_message,1,1)
        self.layout.addWidget(self.bot_name,3,0)
        self.layout.addWidget(self.response,3,1)
        self.layout.addWidget(self.button_ok,5,0)
        
        # Pour prendre les layouts configurés ci-dessus dans notre fenêtre
        self.container.setLayout(self.layout)
        self.setCentralWidget(self.container)
        
        # Connection 
        self.button_ok.setStyleSheet(open("QPushButton.css","r").read())
        self.button_ok.clicked.connect(self.send_message)

        self.message.returnPressed.connect(self.send_message)
        
    def send_message(self):
        # Récupération du texte du message de l'uilisateur
        self.message_text = self.message.text()
        
        
        # Mise à Jour du label pour afficher la demande de l'utilisateur
        self.response_message.setText(self.message_text)
        
        # Récupération du texte du message du bot
        self.response_bot = generate_response(self.message_text)
        
        # Mise à Jour du label pour afficher la réponse du bot
        self.response.setText(self.response_bot)
        
        self.message.clear()
    
    
    
        


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())