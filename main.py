import sys

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from biayaantar import biayaantar
from berita import berita
from admin import admin
from jasalaundry import jasalaundry
from pemesanan import pemesanan


class halamanUtama(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        fileformutama = QFile("main.ui")
        fileformutama.open(QFile.ReadOnly)
        formloader = QUiLoader()
        self.formutama = formloader.load(fileformutama,self)
        self.setMenuBar(self.formutama.menuBar())
        self.resize(self.formutama.size())
        self.formutama.actionBiayaAntar.triggered.connect(self.bukabiayaantar)
        self.formutama.actionJasaLaundry.triggered.connect(self.bukajasalaundry)
        self.formutama.actionAdmin.triggered.connect(self.bukaadmin)
        self.formutama.actionPemesanan.triggered.connect(self.bukapemesanan)
        self.formutama.actionBerita.triggered.connect(self.bukaberita)

    def bukabiayaantar(self):
        self.formbiayaantar = biayaantar()
        self.formbiayaantar.show()

    def bukapemesanan(self):
        self.formpemesanan = pemesanan()
        self.formpemesanan.show()

    def bukaadmin(self):
        self.formadmin = admin()
        self.formadmin.show()

    def bukajasalaundry(self):
         self.formjasalaundry = jasalaundry()
         self.formjasalaundry.show()

    def bukaberita(self):
        self.formberita = berita()
        self.formberita.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = halamanUtama()
    widget.show()
    sys.exit(app.exec())
