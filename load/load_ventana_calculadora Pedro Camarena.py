from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora

class MenuPrincipal(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        #indicar la ventana a la que se esta
        #llamando
        uic.loadUi("gui/ventana_calculadora_ui",self)
        #mostrar ventana
        self.show()
        self.boton_sumar.clicked.connect(self.botonSumarClick)
    def botonSumarClick(self):
        #Extraer los valores de las cajas de texto
        #y pasarlos a las propiedades
        #num1 y num2
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        #Crear objeto d la clase caluladora
        #y pasarle los valores como parametro
        cal = calculadora(num1,num2)
        #Llamar al metodo para sumar
        cal.calculadora.Suma()
        #Mostrar el resultado en la etiqueta
        #de la interfaz
        self.label_resultado.setText(str(cal.resultado))

