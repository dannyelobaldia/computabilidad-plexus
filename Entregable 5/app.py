import matplotlib
matplotlib.use('Qt5Agg')  # Set the backend to Qt5Agg to work with PyQt5

import matplotlib.pyplot as plt
import os
import sys
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtGui import QDesktopServices
from PyQt5.QtWidgets import QApplication, QGridLayout, QMainWindow, QPushButton, QVBoxLayout, QWidget, QMessageBox, QStackedWidget, QLabel, QTextBrowser

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Aplicacion")
        self.setGeometry(100, 100, 800, 600)

        # Widget principal
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)

        # Stack widget para manejar diferentes paginas
        self.stacked_widget = QStackedWidget()
        self.main_layout.addWidget(self.stacked_widget)

        # Pagina principal
        self.main_page = QWidget()
        self.stacked_widget.addWidget(self.main_page)
        self.create_main_page()

        # Otras paginas / pantallas
        self.create_layouts()

        # Conectar anchorClicked signal
        if hasattr(self, 'test_text'):
            self.test_text.anchorClicked.connect(self.open_link)

    def create_main_page(self):
        layout = QGridLayout(self.main_page)
        layout.setContentsMargins(0, 30, 0, 30)
        
        # Crea los botones para cada opcion en el stack de widgets
        # Layout 1
        self.button1 = QPushButton("Opcion 1")
        self.button1.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        self.button1.setMaximumSize(300, 25)
        layout.addWidget(self.button1)

        # Layout 2
        self.button2 = QPushButton("Opcion 2")
        self.button2.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(2))
        self.button2.setMaximumSize(300, 25)
        layout.addWidget(self.button2)
        
        # Layout 3 Solo muestra directamente un mensaje en una nueva pestaña
        self.button3 = QPushButton("Opcion 3")
        self.button3.clicked.connect(self.show_message_1)
        self.button3.setMaximumSize(300, 25)
        layout.addWidget(self.button3)
        
        # Boton de salida
        exit_button = QPushButton("Salir")
        exit_button.clicked.connect(self.close)
        exit_button.setMaximumSize(300, 25)
        layout.addWidget(exit_button)
    
    def create_layouts(self):
        # Opcion 1
        option1 = QWidget()
        option1_layout = QVBoxLayout(option1)

        # QTextBrowser para mostrar texto grande y con hyperlinks
        self.test_text = QTextBrowser()
        self.test_text.setOpenExternalLinks(True)  # Si esto es false se borra en QT

        # Read text from file
        file_name = "mplus.xml"
        if getattr(sys, 'frozen', False):
            # The application is running in a bundle
            file_path = os.path.join(sys._MEIPASS, file_name)
        else:
            # The application is not running in a bundle
            file_path = os.path.join(os.path.dirname(__file__), file_name)

        print("Buscando en:", file_path)  # Debugging

        try:
            with open(file_path, 'r') as file:
                file_content = file.read()
                self.test_text.setHtml(file_content)  # Si lo lee como txt puro no se ve
        except FileNotFoundError:
            self.test_text.setText(f"File not found: {file_path}")
        except Exception as e:
            self.test_text.setText(f"Error reading file: {e}")

        option1_layout.addWidget(self.test_text)

        # Button to show a message
        option1_button = QPushButton("Toca aquí")
        option1_button.clicked.connect(self.show_message_1)
        option1_button.setMaximumSize(300, 25)
        option1_layout.addWidget(option1_button)

        # Button to go back to the main screen
        back_button1 = QPushButton("Volver")
        back_button1.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        back_button1.setMaximumSize(300, 25)
        option1_layout.addWidget(back_button1)

        self.stacked_widget.addWidget(option1)

        # Opcion 2
        
        # Create the canvas with matplotlib
        self.figure, self.ax = plt.subplots()
        self.canvas = FigureCanvas(self.figure)

        # Set up empty plot
        self.initialize_plot()

        # Create layout with an empty canvas
        option2 = QWidget()
        option2_layout = QVBoxLayout(option2)
        option2_label = QLabel("Esta es la opción 2")
        option2_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        option2_layout.addWidget(option2_label)
        option2_layout.addWidget(self.canvas)
        option2.setLayout(option2_layout)

        # Button to load the bar chart on the canvas
        option2_button = QPushButton("Cargar datos al canvas")
        option2_button.clicked.connect(self.plot_data1)
        option2_layout.addWidget(option2_button)

        # Button to clear the canvas
        option2_button2 = QPushButton("Limpiar canvas")
        option2_button2.clicked.connect(self.unplot_data1)
        option2_layout.addWidget(option2_button2)

        # Return to the main screen
        back_button2 = QPushButton("Volver")
        back_button2.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        option2_layout.addWidget(back_button2)

        self.stacked_widget.addWidget(option2)
        
    def show_message_1(self):
        QMessageBox.information(self, "Mensaje", "Ha aparecido un mensaje salvaje!")

    def initialize_plot(self):
        self.ax.clear()
        self.ax.set_xlabel('Base Stat Value')
        self.ax.set_ylabel('Stat Category')
        self.ax.set_xlim(0, 150)
        self.ax.set_ylim(-1, 6)
        self.ax.set_yticks(range(6))
        self.ax.set_yticklabels(['HP', 'Attack', 'Defense', 'Sp. Attack', 'Sp. Defense', 'Speed'])
        self.figure.tight_layout()
        self.canvas.draw()
    
    def plot_data1(self):
        self.ax.clear()

        # Data Sylveon
        stats = ['HP', 'Attack', 'Defense', 'Sp. Attack', 'Sp. Defense', 'Speed']
        baseStats = [95, 65, 65, 110, 130, 60]
        colors = ['#FF9999', '#FFCC99', '#99CCFF', '#FFCCFF', '#99FF99', '#CC99FF']

        # Create axis data
        self.ax.barh(stats, baseStats, color=colors)
        self.ax.set_xlabel('Base Stat Value')
        self.ax.set_ylabel('Stat Category')
        self.ax.set_title('Sylveon Base Stats')
        self.ax.set_xlim(0, 150)
        self.figure.tight_layout()

        # Refresh the plot
        self.canvas.draw()

    def unplot_data1(self):
        self.ax.clear()
        self.initialize_plot()
        self.canvas.draw()

    def open_link(self, url):
        # Open the link
        # TODO(anyone): Investigar si se pueden ver desde el mismo QT.
        QDesktopServices.openUrl(QUrl(url.toString()))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowTitle('App Prototipo Plexus')
    window.show()
    sys.exit(app.exec_())
