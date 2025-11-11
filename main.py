from PyQt5 import uic, QtCore, QtGui
from alignment import *
import sys
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton


class MainWindow(QMainWindow, QWidget):
    def __init__(self):
        super(MainWindow, self).__init__()
        uic.loadUi('MainWindow.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.btn_1.clicked.connect(self.Spravka)
        self.btn_2.clicked.connect(self.Table)
        self.next.clicked.connect(self.MainWindow_1)
        self.but1.clicked.connect(self.Kinem)

    def MainWindow_1(self):
        self.close()
        self.I = MainWindow_1()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Kinem(self):
        self.close()
        self.I = Kinematika()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Spravka(self):
        self.close()
        self.I = Spravka(MainWindow)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Table(self):
        self.close()
        self.I = Table(MainWindow)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class Kinematika(QMainWindow, QWidget):
    def __init__(self):
        super(Kinematika, self).__init__()
        uic.loadUi('Kinematika.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.btn_2.clicked.connect(self.close_this)
        self.btn_1.clicked.connect(self.Spravka)
        self.next.clicked.connect(self.Kinematika_1)

    def Kinematika_1(self):
        self.close()
        self.I = Kinematika_1()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def close_this(self):
        self.close()
        self.I = MainWindow()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Spravka(self):
        self.close()
        self.I = Spravka(Kinematika)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class Kinematika_1(QMainWindow, QWidget):
    def __init__(self):
        super(Kinematika_1, self).__init__()
        uic.loadUi('Kinematika_1.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.btn_2.clicked.connect(self.close_this)
        self.back.clicked.connect(self.Kinematika)
        self.btn_1.clicked.connect(self.Spravka)

    def Kinematika(self):
        self.close()
        self.I = Kinematika()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Spravka(self):
        self.close()
        self.I = Spravka(Kinematika_1)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def close_this(self):
        self.close()
        self.I = MainWindow()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class MainWindow_1(QMainWindow, QWidget):
    def __init__(self):
        super(MainWindow_1, self).__init__()
        uic.loadUi('MainWindow_1.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.btn_1.clicked.connect(self.Spravka)
        self.btn_2.clicked.connect(self.Table)
        self.back.clicked.connect(self.close_this)
        self.next.clicked.connect(self.MainWindow_2)

    def MainWindow_2(self):
        self.close()
        self.I = MainWindow_2()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def close_this(self):
        self.close()
        self.I = MainWindow()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Spravka(self):
        self.close()
        self.I = Spravka(MainWindow_1)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Table(self):
        self.close()
        self.I = Table(MainWindow_1)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class MainWindow_2(QMainWindow, QWidget):
    def __init__(self):
        super(MainWindow_2, self).__init__()
        uic.loadUi('MainWindow_2.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.back.clicked.connect(self.close_this)
        self.btn_1.clicked.connect(self.Spravka)
        self.btn_2.clicked.connect(self.Table)

    def close_this(self):
        self.close()
        self.I = MainWindow_1()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Spravka(self):
        self.close()
        self.I = Spravka(MainWindow_2)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Table(self):
        self.close()
        self.I = Table(MainWindow_2)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class Table(QMainWindow, QWidget):
    def __init__(self, class_name):
        super(Table, self).__init__()
        uic.loadUi('Table.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.Inc = class_name
        self.btn_2.clicked.connect(self.close_this)
        self.but1.clicked.connect(self.Table_Plotnosti)

    def Table_Plotnosti(self):
        self.close()
        self.I = Table_Plotnosti(self.Inc)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def close_this(self):
        self.close()
        self.I = self.Inc()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class Table_Plotnosti(QMainWindow, QWidget):
    def __init__(self, class_name):
        super(Table_Plotnosti, self).__init__()
        uic.loadUi('Plotnost.ui', self)
        self.Inc = class_name
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.btn_2.clicked.connect(self.back)

    def back(self):
        self.close()
        self.I = Table(self.Inc)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 700, 933)


class Spravka(QMainWindow, QWidget):
    def __init__(self, class_name):
        super(Spravka, self).__init__()
        uic.loadUi('Spravka.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.Inc = class_name
        self.btn_2.clicked.connect(self.close_this)
        self.but1.clicked.connect(self.Vopros)
        self.but2.clicked.connect(self.Help)

    def close_this(self):
        self.close()
        self.I = self.Inc()
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def Vopros(self):
        self.close()
        self.I = Vopros(self.Inc)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()


    def Help(self):
        self.close()
        self.I = Help(self.Inc)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class Vopros(QMainWindow, QWidget):
    def __init__(self, class_window):
        super(Vopros, self).__init__()
        uic.loadUi('Vopros.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.Win = class_window
        self.btn_2.clicked.connect(self.close_this)

    def close_this(self):
        self.close()
        self.I = Spravka(self.Win)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


class Help(QMainWindow, QWidget):
    def __init__(self, class_window):
        super(Help, self).__init__()
        uic.loadUi('Help.ui', self)
        self.setWindowIcon(QtGui.QIcon('Иконка.png'))
        self.Win = class_window
        self.btn_2.clicked.connect(self.close_this)

    def close_this(self):
        self.close()
        self.I = Spravka(self.Win)
        self.I.set_geometry(self.x(), self.y())
        self.I.show()

    def set_geometry(self, x, y):
        self.setGeometry(x, y + 31, 570, 251)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MainWindow()
    ex.show()
    sys.exit(app.exec())