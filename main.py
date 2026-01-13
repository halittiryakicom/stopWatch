from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLineEdit
from PyQt5.QtGui import QIntValidator
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtWidgets import QHBoxLayout

class Kronometre(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Geri Sayım Kronometresi")
        self.setFixedSize(400, 300)
        self.setStyleSheet("background-color: #F1F0E8;")

        # Zamanlayıcı
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)
        self.remaining_time = 0
        self.is_paused = False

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
        layout.addLayout(button_layout)
        layout.addWidget(self.start_button)
        layout.addWidget(self.stop_button)
        layout.addWidget(self.reset_button)
        self.setLayout(layout)

        # Zaman ekleme fonksiyonu
        def add_time(self, minutes):
            time_text = self.time_display.text()
            try:
                cur_minutes, cur_seconds = map(int, time_text.split(":"))
            except ValueError:
                cur_minutes, cur_seconds = 0, 0
            total_seconds = cur_minutes * 60 + cur_seconds + minutes * 60
            new_minutes = total_seconds // 60
            new_seconds = total_seconds % 60
            self.time_display.setText(f"{new_minutes:02d}:{new_seconds:02d}")

        # add_time fonksiyonunu sınıfa ekle
        Kronometre.add_time = add_time

    def start_timer(self):
        if self.is_paused:
            self.timer.start(1000)
            self.is_paused = False
        else:
            time_text = self.time_display.text()
            try:
                minutes, seconds = map(int, time_text.split(":"))
                self.remaining_time = minutes * 60 + seconds
                self.time_display.setText(f"{minutes}:{seconds:02d}")
                self.timer.start(1000)
            except ValueError:
                self.time_display.setText("00:00")

    def pause_timer(self):
        if self.timer.isActive():
            self.timer.stop()
            self.is_paused = True

    def update_display(self):
        time_text = self.time_display.text()
        try:
            minutes, seconds = map(int, time_text.split(":"))
            self.remaining_time = minutes * 60 + seconds
        except ValueError:
            self.remaining_time = 0

        if self.remaining_time > 0:
            self.remaining_time -= 1
            minutes = self.remaining_time // 60
            seconds = self.remaining_time % 60
            self.time_display.setText(f"{minutes:02d}:{seconds:02d}")
        else:
            self.timer.stop()

    def reset_timer(self):
        self.timer.stop()
        self.time_display.setText("00:00")
        self.is_paused = False
        

if __name__ == '__main__':
    app = QApplication([])
    window = Kronometre()
    window.show()
    app.exec_()
