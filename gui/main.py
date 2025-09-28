import sys
import os
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtWidgets import QApplication, QMessageBox
from core.calculo_conductor import calcular_corriente_nominal, calcular_calibre_y_caida_tension


# Constantes globales
EFICIENCIA = 0.8  # Eficiencia del sistema
FP = 0.8  # Factor de potencia

class MainWindow:
    def __init__(self):
        # Cargar la interfaz de usuario desde el archivo .ui
        loader = QUiLoader()
        ui_path = os.path.join(os.path.dirname(__file__), "main.ui")  # Ruta del archivo .ui
        ui_file = QFile(ui_path)  # Abrir el archivo .ui
        ui_file.open(QFile.ReadOnly)  # Abrir en modo solo lectura
        self.window = loader.load(ui_file)  # Cargar la ventana principal desde el archivo .ui
        ui_file.close()  # Cerrar el archivo .ui

        # Conectar el botón "Calcular" con la función calcular
        self.window.calcularBtn.clicked.connect(self.calcular)


    def calcular(self):
        try:
            # Obtener los valores ingresados por el usuario
            potencia = float(self.window.potenciaInput.text())  # Potencia ingresada
            tension = float(self.window.tensionCombo.currentText())  # Tensión seleccionada
            longitud = float(self.window.longitudInput.text())  # Longitud ingresada

            # Realizar los cálculos necesarios
            corriente = calcular_corriente_nominal(potencia, tension, EFICIENCIA, FP)  # Calcular corriente nominal
            calibre, caida, excede = calcular_calibre_y_caida_tension(corriente, longitud, tension)  # Calcular calibre y caída de tensión

            # Mostrar los resultados en los labels correspondientes
            self.window.corrienteLabel.setText(f"{corriente:.2f} A")  # Mostrar corriente calculada
            self.window.calibreLabel.setText(calibre)  # Mostrar calibre calculado
            self.window.caidaLabel.setText(f"{caida:.2f} %")  # Mostrar caída de tensión calculada

            # Mostrar advertencias si es necesario
            if excede:
                QMessageBox.warning(
                    self.window,
                    "Aviso",
                    f"La corriente de diseño excede el rango de la tabla.\n"
                    f"Se ha seleccionado el mayor calibre disponible ({calibre}).\n"
                    "Por favor consulte la normativa o un ingeniero para confirmar."
                )
            elif caida > 3:
                QMessageBox.warning(
                    self.window,
                    "Advertencia",
                    "⚠ La caída de tensión supera el 3% recomendado.\n"
                    "Considere usar un calibre mayor o reducir la distancia."
                )

        except ValueError:
            # Mostrar un mensaje de error si los valores ingresados no son válidos
            QMessageBox.warning(self.window, "Error", "Por favor ingrese solo números válidos.")

    def show(self):
        # Mostrar la ventana principal
        self.window.show()

# Punto de entrada de la aplicación
if __name__ == "__main__":
    app = QApplication(sys.argv)  # Crear la instancia de la aplicación
    ventana = MainWindow()  # Crear la ventana principal
    ventana.show()  # Mostrar la ventana principal
    sys.exit(app.exec())  # Ejecutar el bucle de eventos de la aplicación
