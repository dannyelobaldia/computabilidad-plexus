import sys
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QGridLayout, QMainWindow, QPushButton, QVBoxLayout, QWidget, QHBoxLayout, QMessageBox, QStackedWidget, QLayout, QLabel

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
        
        # Layout 3 Solo muestra directamente un mensaje en una nueva pestania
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
        option1_layout = QGridLayout(option1)
        option1_label = QLabel("Esta es la opcion 1")
        option1_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        option1_layout.addWidget(option1_label)
        
        option1_button = QPushButton("Toca aqui")
        option1_button.clicked.connect(self.show_message_1)
        option1_button.setMaximumSize(300, 25)
        option1_layout.addWidget(option1_button)

        # Volver a la pantalla principal
        back_button1 = QPushButton("Volver")
        back_button1.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        back_button1.setMaximumSize(300, 25)
        option1_layout.addWidget(back_button1)

        self.stacked_widget.addWidget(option1)
        
        # Opcion 2
        
        # Crear un canvas con matplotlib
        self.figure, self.ax = plt.subplots()
        self.canvas = FigureCanvas(self.figure)

        # Crear layout con un canvas vacio
        option2 = QWidget()
        option2_layout = QVBoxLayout(option2)
        option2_label = QLabel("Esta es la opcion 2")
        option2_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        option2_layout.addWidget(option2_label)
        option2_layout.addWidget(self.canvas)
        option2.setLayout(option2_layout)
        
        # Boton para cargar canvas
        option2_button = QPushButton("Cargar datos al canvas")
        option2_button.clicked.connect(self.plot_data1)
        #option2_button.setMaximumSize(600, 25)
        option2_layout.addWidget(option2_button)
        
        # Boton para limpiar canvas
        option2_button2 = QPushButton("Limpiar canvas")
        option2_button2.clicked.connect(self.unplot_data1)
        #option2_button2.setMaximumSize(600, 25)
        option2_layout.addWidget(option2_button2)

        # Volver a la pantalla principal
        back_button2 = QPushButton("Volver")
        back_button2.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        #back_button2.setMaximumSize(600, 25)
        option2_layout.addWidget(back_button2)

        self.stacked_widget.addWidget(option2)
        
    def show_message_1(self):
        QMessageBox.information(self, "Mensaje", "Ha aparecido un mensaje salvaje!")
    
    def plot_data1(self):
        # Limpiar el grafico anterior, si hubiera uno
        self.ax.clear()

        # Informacion generica
        x = [1, 2, 3, 4, 5]
        y = [1, 4, 9, 16, 25]
        self.ax.plot(x, y, 'b-o', label='Data 1')

        self.ax.set_title("Plot 1")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")
        self.ax.legend()

        self.canvas.draw()
        
    def unplot_data1(self):
        self.ax.clear()
        self.canvas.draw()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowTitle('GUI Basica')
    window.show()
    sys.exit(app.exec_())
