import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QLineEdit,
    QLabel,
    QVBoxLayout
)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()


    def init_ui(self):
        self.setWindowTitle("pyqt6: widgets")
        self.resize(400, 300)

        self.label = QLabel("введите имя")
        self.input_name = QLineEdit()
        self.button = QPushButton("показать")

        self.button.clicked.connect(self.on_click)



        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input_name)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def on_click(self):
        name = self.input_name.text()
        self.label.setText(f"Привет, {name}!")  

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())


