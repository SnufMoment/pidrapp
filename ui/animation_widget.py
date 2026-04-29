from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, Qt, pyqtSignal
from PyQt5.QtGui import QFont
import random


class Animka(QWidget):
    animation_finished = pyqtSignal()
    result_ready = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.label = QLabel("Готов к выбору", self)
        self.label.setAlignment(Qt.AlignCenter)
        font = QFont("Segoe UI", 26, QFont.Bold)
        self.label.setFont(font)

        self.label.setStyleSheet("""
            color: #FFFFFF;
            background-color: #2A2A40;
            border-radius: 12px;
            font-weight: bold;
            padding: 15px;
            
            
        """)

        layout = QVBoxLayout(self)
        layout.addWidget(self.label)
        self.setLayout(layout)

        self.is_animating = False
        self.cycle_count = 0
        self.max_cycles = 55
        self.current_delay = 50

    def start(self):
        self.is_animating = True
        self.cycle_count = 0
        self.current_delay = 50
        self._cycle()

    def _cycle(self):
        if not self.is_animating or self.cycle_count >= self.max_cycles:
            self.animation_finished.emit()
            return

        self.label.setText(random.choice(["Пидр", "Не пидр"]))
        colors = ["#E74C3C", "#3498DB", "#2ECC71", "#9B59B6", "#F39C12", "#1ABC9C", "#FF5722", "#00BCD4"]
        color = random.choice(colors)

        self.label.setStyleSheet(f"""
            background-color: {color};
            color: white;
            border-radius: 12px;
            font-weight: bold;
            padding: 15px;
        """)
        self.cycle_count += 1

        self.current_delay = 50 + int((self.cycle_count / self.max_cycles) * 130)
        QTimer.singleShot(self.current_delay, self._cycle)

    def finalize(self, result: str):
        self.is_animating = False
        bg_color = "#E91E63" if result == "Пидр" else "#00BCD4"
        self.label.setText(result)
        self.label.setStyleSheet(f"""
            background-color: {bg_color};
            color: white;
            border-radius: 15px;
            font-size: 36px;
            font-weight: bold;
            padding: 20px;
        """)
        self.result_ready.emit(result)