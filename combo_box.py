import sys

from PyQt6.QtWidgets import QComboBox, QApplication, QWidget, QPushButton, QLabel

def ler_combobox():
    valor = combo.currentText()
    label2.setText(valor)

app = QApplication(sys.argv)

janela = QWidget()
janela.resize(500,500)

botao = QPushButton("mostrar opção", janela)
botao.setGeometry(300, 90, 130, 80)
botao.clicked.connect(ler_combobox)

label = QLabel(janela)
label.move(10,300)
label.setText("OPÇÃO SELECIONADA: ")

label2 = QLabel(janela)
label2.move(140,300)
label2.setText("                              ")

combo = QComboBox(janela)
combo.addItem("Selecione uma linguagem de programação")
combo.addItem("Java")
combo.addItem("Python")
combo.addItem("TypeScript")
combo.addItem("Rust")
combo.addItem("PHP")
combo.move(20,20)

janela.show()
app.exec()

