import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QFormLayout,
    QComboBox,
    QSpinBox,
    QPushButton,
    QLabel,
)


class CinemaBoxOffice(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Касса кинотеатра")
        self.setGeometry(100, 100, 350, 250)

        form = QFormLayout(self)

        self.film = QComboBox()
        self.film.addItems(["Планета океан", "Тайна маяка", "Пятый ряд"])
        form.addRow("Фильм", self.film)

        self.session = QComboBox()
        self.session.addItem("12:00", 200)
        self.session.addItem("16:00", 300)
        self.session.addItem("20:00", 400)
        form.addRow("Сеанс", self.session)

        self.tickets = QSpinBox()
        self.tickets.setRange(1, 10)
        form.addRow("Билеты", self.tickets)

        self.button = QPushButton("Рассчитать")
        self.button.clicked.connect(self.calculate)
        form.addRow(self.button)

        self.receipt = QLabel("Выберите билеты и нажмите «Рассчитать»")
        form.addRow(self.receipt)

    def calculate(self):
        film = self.film.currentText()
        session = self.session.currentText()
        price = self.session.currentData()
        count = self.tickets.value()
        total = price * count

        text = (
            f"{film} · {session}\n"
            f"Билеты – {count} × {price} ₽\n"
            f"К оплате – {total} ₽"
        )
        self.receipt.setText(text)


app = QApplication(sys.argv)
window = CinemaBoxOffice()
window.show()
sys.exit(app.exec())
