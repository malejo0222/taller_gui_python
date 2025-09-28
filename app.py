# Importar los módulos necesarios
import sys  # Proporciona acceso a parámetros y funciones específicos del sistema
from PySide6.QtWidgets import QApplication  # Módulo de PySide6 para crear la instancia de la aplicación

from gui.main import MainWindow

# Punto de entrada de la aplicación
if __name__ == "__main__":
    # Crear una instancia de QApplication
    app = QApplication(sys.argv)  # QApplication gestiona recursos y configuraciones a nivel de aplicación

    # Crear y mostrar la ventana principal
    main = MainWindow()  # Instanciar la clase MainWindow
    main.show()  # Mostrar la ventana principal en la pantalla

    # Ejecutar el bucle de eventos de la aplicación
    sys.exit(app.exec())  # Salir de la aplicación cuando termine el bucle de eventos
