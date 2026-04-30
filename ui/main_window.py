from PyQt5.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QWidget, QMessageBox
from PyQt5.QtCore import QTimer
import pygame
import os
from ui.animation_widget import Animka
from core.randomizer import randome
from utils import get_resource_path


class Window(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pidor Randomizer v1.0")
        self.resize(480, 340)
        self.setStyleSheet("QMainWindow { background-color: #1A1A2E; }")

        try:
            pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        except pygame.error as e:
            print(f"[WARN] Не удалось инициализировать аудио: {e}")
            pygame.mixer.quit()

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

        try:
            self.spin_sound = pygame.mixer.Sound(get_resource_path("resources/spin.wav"))
            self.spin_sound.set_volume(0.8)
            self.sound_pidr = pygame.mixer.Sound(get_resource_path("resources/result_pidr.wav"))
            self.sound_not_pidr = pygame.mixer.Sound(get_resource_path("resources/result_not_pidr.wav"))
        except pygame.error as e:
            print(f"[WARN] Не удалось загрузить звуки: {e}")
            self.spin_sound = None
            self.sound_pidr = None
            self.sound_not_pidr = None

        self.spin_timer = QTimer()
        self.spin_timer.timeout.connect(self._play_spin_loop)

    def _play_spin_loop(self):
        if self.spin_sound and self.spin_sound.get_num_channels() == 0:
            self.spin_sound.play(loops=0)

    def on_start(self):
        if pygame.mixer.get_init():
            pygame.mixer.stop()
        self.spin_timer.stop()

        if self.spin_sound:
            self.spin_sound.play(loops=-1)

        self.btn.setEnabled(False)
        self.anim_widget.start()

    def on_animation_done(self):
        self.spin_timer.stop()
        if self.spin_sound:
            self.spin_sound.stop()
        result = randome()
        self.anim_widget.finalize(result)

    def on_result(self, result):
        if pygame.mixer.get_init():
            if result == "Пидр" and self.sound_pidr:
                self.sound_pidr.play()
            elif self.sound_not_pidr:
                self.sound_not_pidr.play()

        self.btn.setEnabled(True)

        msg = QMessageBox(self)
        msg.setWindowTitle("Результат")
        msg.setText(f"Выпало: {result}")
        msg.setIcon(QMessageBox.Information)
        msg.setStyleSheet("QLabel { font-size: 16px; }")
        msg.exec_()

    def closeEvent(self, event):
        if pygame.mixer.get_init():
            pygame.mixer.quit()
        event.accept()