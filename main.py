from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLineEdit, QMessageBox, QHBoxLayout, QProgressBar, QSystemTrayIcon, QMenu
from PyQt5.QtGui import QIntValidator, QIcon, QColor, QPalette
from PyQt5.QtCore import QTimer, Qt
import sys

class Kronometre(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Geri Sayım Kronometresi")
        self.setFixedSize(400, 380)
        self.setStyleSheet("background-color: #F1F0E8;")

        # Zamanlayıcı
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)
        self.remaining_time = 0
        self.is_paused = False
        self.initial_time = 0  # Başlangıç süresi (ilerleme çubuğu için)

        # Geri sayım göstergesi
        self.time_display = QLineEdit("00:00", self)
        self.time_display.setStyleSheet("""
            QLineEdit {
            font-size: 44px; 
            color: #000000; 
            padding: 20px;
            border-radius: 10px;
            background-color: #FFFFFF;
            border: 2px solid #CCCCCC;
            }
        """)
        self.time_display.setAlignment(Qt.AlignCenter)
        
        # İlerleme çubuğu
        self.progress_bar = QProgressBar(self)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #CCCCCC;
                border-radius: 5px;
                background-color: #ffffff;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
            }
        """)
        self.progress_bar.setValue(0)
        self.progress_bar.setVisible(False)
        
        # Zaman arttırıcı butonlar
        self.plus1_button = QPushButton("+1", self)
        self.plus1_button.setStyleSheet("""
            QPushButton {
            background-color: #4CAF50;
            font-family: Calibri, sans-serif;
            color: white;
            font-size: 20px;
            font-weight: bold;
            border-radius: 10px;
            padding: 6px;
            border: none;
            height: 30px;
            }
            QPushButton:hover {
            background-color: #388E3C;
            }
        """)
        self.plus1_button.clicked.connect(lambda: self.add_time(1))

        self.plus5_button = QPushButton("+5", self)
        self.plus5_button.setStyleSheet("""
            QPushButton {
            background-color: #4CAF50;
            font-family: Calibri, sans-serif;
            color: white;
            font-size: 20px;
            font-weight: bold;
            border-radius: 10px;
            padding: 6px;
            border: none;
            height: 30px;
            }
            QPushButton:hover {
            background-color: #388E3C;
            }
        """)
        self.plus5_button.clicked.connect(lambda: self.add_time(5))

        self.plus10_button = QPushButton("+10", self)
        self.plus10_button.setStyleSheet("""
            QPushButton {
            background-color: #4CAF50;
            font-family: Calibri, sans-serif;
            color: white;
            font-size: 20px;
            font-weight: bold;
            border-radius: 10px;
            padding: 6px;
            border: none;
            height: 30px;
            }
            QPushButton:hover {
            background-color: #388E3C;
            }
        """)
        self.plus10_button.clicked.connect(lambda: self.add_time(10))


         # Başlat butonu
        self.start_button = QPushButton("Başlat", self)
        self.start_button.setStyleSheet("""
            QPushButton {
            background-color: #2196F3; 
            color: white; 
            font-size: 18px; 
            border-radius: 10px; 
            padding: 10px;
            border: none;
            }
            QPushButton:hover {
            background-color: #1976D2;
            }
        """)
        self.start_button.clicked.connect(self.start_timer)

        # Durdur butonu
        self.stop_button = QPushButton("Durdur", self)
        self.stop_button.setStyleSheet("""
            QPushButton {
            background-color: #FFEB3B; 
            color: black; 
            font-size: 18px; 
            border-radius: 10px; 
            padding: 10px;
            border: none;
            }
            QPushButton:hover {
            background-color: #fdd835;
            }
        """)
        self.stop_button.clicked.connect(self.pause_timer)

        # Sıfırla butonu
        self.reset_button = QPushButton("Sıfırla", self)
        self.reset_button.setStyleSheet("""
            QPushButton {
            background-color: #F44336; 
            color: white; 
            font-size: 18px; 
            border-radius: 10px; 
            padding: 10px;
            border: none;
            }
            QPushButton:hover {
            background-color: #e53935;
            }
        """)
        self.reset_button.clicked.connect(self.reset_timer)

        # Butonları yatay olarak yerleştir
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.plus1_button)
        button_layout.addWidget(self.plus5_button)
        button_layout.addWidget(self.plus10_button)

        layout = QVBoxLayout()
        layout.addWidget(self.time_display)
        layout.addWidget(self.progress_bar)
        layout.addLayout(button_layout)
        layout.addWidget(self.start_button)
        layout.addWidget(self.stop_button)
        layout.addWidget(self.reset_button)
        self.setLayout(layout)
        
        # Sistem tepsisi ikonu setup
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_menu = QMenu()
        
        show_action = self.tray_menu.addAction("Pencereyi Aç")
        show_action.triggered.connect(self.show_window)
        
        self.tray_menu.addSeparator()
        
        hide_action = self.tray_menu.addAction("Gizle")
        hide_action.triggered.connect(self.hide_window)
        
        exit_action = self.tray_menu.addAction("Çıkış")
        exit_action.triggered.connect(QApplication.quit)
        
        self.tray_icon.setContextMenu(self.tray_menu)
        self.tray_icon.activated.connect(self.handle_tray_activation)
        self.tray_icon.show()

    def _set_display_from_seconds(self):
        minutes = self.remaining_time // 60
        seconds = self.remaining_time % 60
        self.time_display.setText(f"{minutes:02d}:{seconds:02d}")

    def add_time(self, minutes):
        time_text = self.time_display.text()
        try:
            cur_minutes, cur_seconds = map(int, time_text.split(":"))
            base_seconds = (cur_minutes * 60) + cur_seconds
        except ValueError:
            base_seconds = max(0, self.remaining_time)

        total_seconds = base_seconds + (minutes * 60)
        if total_seconds < 0:
            self.timer.stop()
            self.remaining_time = 0
            self._set_display_from_seconds()
            QMessageBox.warning(self, "Uyarı", "Negatif süreye geçilemez. Sayaç 00:00 olarak durduruldu.")
            return

        self.remaining_time = total_seconds
        self._set_display_from_seconds()

    def start_timer(self):
        if self.is_paused:
            if self.remaining_time <= 0:
                self.timer.stop()
                self.remaining_time = 0
                self._set_display_from_seconds()
                QMessageBox.warning(self, "Uyarı", "Süre 00:00. Başlatmak için önce süre ekleyin.")
                self.is_paused = False
                return
            self.timer.start(1000)
            self.is_paused = False
        else:
            time_text = self.time_display.text()
            try:
                minutes, seconds = map(int, time_text.split(":"))
                self.remaining_time = minutes * 60 + seconds
                if self.remaining_time <= 0:
                    self.timer.stop()
                    self.remaining_time = 0
                    self._set_display_from_seconds()
                    QMessageBox.warning(self, "Uyarı", "Süre 00:00. Başlatmak için önce süre ekleyin.")
                    return

                self.initial_time = self.remaining_time  # Başlangıç süresi kaydedildi
                self.progress_bar.setVisible(True)
                self.progress_bar.setValue(100)
                self._set_display_from_seconds()
                self.timer.start(1000)
            except ValueError:
                self.timer.stop()
                self.remaining_time = 0
                self.time_display.setText("00:00")

    def pause_timer(self):
        if self.timer.isActive():
            self.timer.stop()
            self.is_paused = True

    def update_display(self):
        if self.remaining_time < 0:
            self.timer.stop()
            self.remaining_time = 0
            self._set_display_from_seconds()
            QMessageBox.warning(self, "Uyarı", "Negatif süreye geçilemez. Sayaç otomatik durduruldu.")
            return

        if self.remaining_time == 0:
            self.timer.stop()
            self._set_display_from_seconds()
            self.progress_bar.setVisible(False)
            QApplication.beep()
            QMessageBox.information(self, "Süre Doldu", "⏰ Süre doldu! Sayaç 00:00 konumunda.")
            return

        self.remaining_time -= 1
        self._set_display_from_seconds()
        
        # İlerleme çubuğunu güncelle
        if self.initial_time > 0:
            percentage = int((self.remaining_time / self.initial_time) * 100)
            self.progress_bar.setValue(percentage)
            
            # Son %10 için kırmızı renk uygula
            if percentage <= 10:
                self.progress_bar.setStyleSheet("""
                    QProgressBar {
                        border: 2px solid #CCCCCC;
                        border-radius: 5px;
                        background-color: #ffffff;
                        text-align: center;
                    }
                    QProgressBar::chunk {
                        background-color: #F44336;
                    }
                """)
            else:
                self.progress_bar.setStyleSheet("""
                    QProgressBar {
                        border: 2px solid #CCCCCC;
                        border-radius: 5px;
                        background-color: #ffffff;
                        text-align: center;
                    }
                    QProgressBar::chunk {
                        background-color: #4CAF50;
                    }
                """)

        if self.remaining_time == 0:
            self.timer.stop()
            self.progress_bar.setVisible(False)
            QApplication.beep()
            QMessageBox.information(self, "Süre Doldu", "⏰ Süre doldu! Sayaç 00:00 konumunda.")

    def reset_timer(self):
        self.timer.stop()
        self.remaining_time = 0
        self.initial_time = 0
        self.time_display.setText("00:00")
        self.is_paused = False
        self.progress_bar.setVisible(False)
    
    def keyPressEvent(self, event):
        """Klavye kısayolları: Space=Başlat/Durdur, R=Sıfırla, +=+1 dakika, -/-1 dakika"""
        if event.key() == Qt.Key_Space:
            event.accept()
            if self.timer.isActive():
                self.pause_timer()
            else:
                self.start_timer()
        elif event.key() == Qt.Key_R or event.key() == Qt.Key_Delete:
            event.accept()
            self.reset_timer()
        elif event.key() == Qt.Key_Plus or event.key() == Qt.Key_Equal:
            event.accept()
            self.add_time(1)
        elif event.key() == Qt.Key_Minus:
            event.accept()
            self.add_time(-1)
        else:
            super().keyPressEvent(event)
    
    def closeEvent(self, event):
        """Pencere kapatılınca sistem tepsisine gizle"""
        event.ignore()
        self.hide_window()
    
    def hide_window(self):
        """Pencereyi sistem tepsisine gizle"""
        self.hide()
        self.tray_icon.showMessage("Geri Sayım Kronometresi", "Uygulama sistem tepsisinde çalışmaya devam ediyor.", QSystemTrayIcon.Information, 2000)
    
    def show_window(self):
        """Sistem tepsisinden pencereyi göster"""
        self.showNormal()
        self.activateWindow()
    
    def handle_tray_activation(self, reason):
        """Tray ikonu tıklandığında pencereyi göster/gizle"""
        if reason == QSystemTrayIcon.DoubleClick or reason == QSystemTrayIcon.Trigger:
            if self.isVisible():
                self.hide_window()
            else:
                self.show_window()
        

if __name__ == '__main__':
    app = QApplication([])
    window = Kronometre()
    window.show()
    app.exec_()
