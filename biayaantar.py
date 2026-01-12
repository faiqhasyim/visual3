import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class biayaantar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_file = QFile("biayaantar.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()
        self.crud = my_cruddb()
        self.form.btnSimpan.clicked.connect(self.doSimpanBiaya)
        self.form.btnUbah.clicked.connect(self.doUbahBiaya)
        self.form.btnHapus.clicked.connect(self.doHapusBiaya)
        self.form.editCari.textChanged.connect(self.doCariBiaya)
        self.form.tabelBiaya.itemClicked.connect(self.doTabelKlik)

        self.tampilDataBiaya()

    def doSimpanBiaya(self):
        if not self.form.editIdBiaya.text().strip():
            QMessageBox.information(None,"Informasi","ID Biaya belum di isi")
            self.form.editIdBiaya.setFocus()
        elif not self.form.editDaerah.text().strip():
            QMessageBox.information(None,"Informasi","Daerah belum di isi")
            self.form.editDaerah.setFocus()
        elif not self.form.editBiaya.text().strip():
            QMessageBox.information(None,"Informasi","Biaya belum di isi")
            self.form.editBiaya.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBiaya.text()
                tempDaerah = self.form.editDaerah.text()
                tempBiaya = self.form.editBiaya.text()
                self.crud.simpanBiayaAntar(tempID, tempDaerah, tempBiaya)
                self.tampilDataBiaya()
            else:
                pass

    def doUbahBiaya(self):
        if not self.form.editIdBiaya.text().strip():
            QMessageBox.information(None,"Informasi","ID Biaya belum di isi. Klik data dari tabel.")
            self.form.editIdBiaya.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBiaya.text()
                tempDaerah = self.form.editDaerah.text()
                tempBiaya = self.form.editBiaya.text()
                self.crud.ubahBiayaAntar(tempID, tempDaerah, tempBiaya)
                self.tampilDataBiaya()
            else:
                pass

    def doHapusBiaya(self):
        if not self.form.editIdBiaya.text().strip():
            QMessageBox.information(None,"Informasi","ID Biaya belum di isi. Klik data dari tabel.")
            self.form.editIdBiaya.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBiaya.text()
                self.crud.hapusBiayaAntar(tempID)
                self.tampilDataBiaya()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataBiaya(self):
        baris = self.crud.dataBiayaAntar()
        self.form.tabelBiaya.setRowCount(0)
        for r in baris:
            i = self.form.tabelBiaya.rowCount()
            self.form.tabelBiaya.insertRow(i)
            self.form.tabelBiaya.setItem(i,0, QTableWidgetItem(str(r["id_biaya"])))
            self.form.tabelBiaya.setItem(i,1, QTableWidgetItem(r["daerah"]))
            self.form.tabelBiaya.setItem(i,2, QTableWidgetItem(r["biaya"]))

        self.bersihkanForm()

    def doCariBiaya(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariBiayaAntar(cari)
        self.form.tabelBiaya.setRowCount(0)
        for r in baris:
            i = self.form.tabelBiaya.rowCount()
            self.form.tabelBiaya.insertRow(i)
            self.form.tabelBiaya.setItem(i,0, QTableWidgetItem(str(r["id_biaya"])))
            self.form.tabelBiaya.setItem(i,1, QTableWidgetItem(r["daerah"]))
            self.form.tabelBiaya.setItem(i,2, QTableWidgetItem(r["biaya"]))

    def bersihkanForm(self):
        self.form.editIdBiaya.clear()
        self.form.editDaerah.clear()
        self.form.editBiaya.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_biaya = self.form.tabelBiaya.item(row, 0).text()
        daerah = self.form.tabelBiaya.item(row, 1).text()
        biaya = self.form.tabelBiaya.item(row, 2).text()

        self.form.editIdBiaya.setText(id_biaya)
        self.form.editDaerah.setText(daerah)
        self.form.editBiaya.setText(biaya)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = biayaantar()
    widget.show()
    sys.exit(app.exec())
