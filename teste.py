import sys
from PyQt6.QtWidgets import QLineEdit, QApplication, QWidget, QPushButton, QLabel


def funcao1():
    label.setText("o texto mudou")
    label.adjustSize()

def funcao2():
    label.setText("outro texto ne")
    label.adjustSize()

def funcao3():
    valor_lido = le.text()
    label.setText(valor_lido)
    label.adjustSize()

app = QApplication(sys.argv)

janela = QWidget()
janela.resize(800,600)
janela.setWindowTitle("janela")

btn = QPushButton("botao 1", janela)
btn.setGeometry(100,100,150,80)
btn.clicked.connect(funcao1)

btn2 = QPushButton("botao 2", janela)
btn2.setGeometry(100,300,150,80)
btn2.clicked.connect(funcao2)

btn3 = QPushButton("botao 3", janela)
btn3.setGeometry(100,500,150,80)
btn3.clicked.connect(funcao3)


label = QLabel("Texto", janela)
label.move(400,100)
label.setStyleSheet('font-size: 30px')

le = QLineEdit("",janela)
le.setGeometry(500,300,150,40)


janela.show()
app.exec()


