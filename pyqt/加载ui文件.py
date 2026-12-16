
import sys
from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QApplication,QWidget
import


# if __name__ == '__main__':
#     app = QApplication(sys.argv)
#     w= QWidget()
#     Ui_Form().setupUi(w)
#     w.show()
#     sys.exit(app.exec())



if __name__ == '__main__':
    app=QApplication(sys.argv)
    ui=uic.loadUi()
    ui.show()

    sys.exit(app.exec())