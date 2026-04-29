from PyQt5.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QWidget, QMessageBox
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent, QSoundEffect
from PyQt5.QtCore import QUrl
from ui.animation_widget import Animka
from core.randomizer import randome
from utils import get_resource_path


class Window(QMainWindow):
    SPIN_START_SECOND = 2.0

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pidor Randomizer v1.0")
        self.resize(480, 340)
        self.setStyleSheet("QMainWindow { background-color: #1A1A2E; }")

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setSpacing(24)
        layout.setContentsMargins(24, 24, 24, 24)

        self.anim_widget = Animka()
        layout.addWidget(self.anim_widget, stretch=3)

        self.btn = QPushButton("🎲 ЗАПУСТИТЬ РАНДОМИЗАТОР")
        self.btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                font-size: 18px;
                padding: 16px;
                border-radius: 10px;
                font-weight: bold;
                letter-spacing: 1px;
            }
            QPushButton:hover { background-color: #F57C00; }
            QPushButton:pressed { background-color: #E65100; }
            QPushButton:disabled { background-color: #4A4A5A; color: #888; }
        """)
        self.btn.clicked.connect(self.on_start)
        layout.addWidget(self.btn, stretch=1)

        self.anim_widget.animation_finished.connect(self.on_animation_done)
        self.anim_widget.result_ready.connect(self.on_result)

        self.spin_player = QMediaPlayer()
        self.spin_player.setMedia(QMediaContent(QUrl.fromLocalFile(get_resource_path("resources/spin.wav"))))
        self.spin_player.setVolume(100)

        self.sound_pidr = QSoundEffect()
        self.sound_pidr.setSource(QUrl.fromLocalFile(get_resource_path("resources/result_pidr.wav")))

        self.sound_not_pidr = QSoundEffect()
        self.sound_not_pidr.setSource(QUrl.fromLocalFile(get_resource_path("resources/result_not_pidr.wav")))

    def on_start(self):
        self.spin_player.stop()
        self.sound_pidr.stop()
        self.sound_not_pidr.stop()

        self.spin_player.setPosition(int(self.SPIN_START_SECOND * 1000))
        self.spin_player.play()

        self.btn.setEnabled(False)
        self.anim_widget.start()

    def on_animation_done(self):
        self.spin_player.stop()
        result = randome()
        self.anim_widget.finalize(result)

    def on_result(self, result):
        if result == "Пидр":
            self.sound_pidr.play()
        else:
            self.sound_not_pidr.play()

        self.btn.setEnabled(True)

        msg = QMessageBox(self)
        msg.setWindowTitle("Результат")
        msg.setText(f"Выпало: {result}")
        msg.setIcon(QMessageBox.Information)
        msg.setStyleSheet("QLabel { font-size: 16px; }")
        msg.exec_()