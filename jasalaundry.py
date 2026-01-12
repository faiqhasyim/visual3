import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class jasalaundry(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_file = QFile("jasalaundry.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()
        self.crud = my_cruddb()
        self.form.btnSimpan.clicked.connect(self.doSimpanJasa)
        self.form.btnUbah.clicked.connect(self.doUbahJasa)
        self.form.btnHapus.clicked.connect(self.doHapusJasa)
        self.form.editCari.textChanged.connect(self.doCariJasa)

        self.tampilDataJasa()

    def doSimpanJasa(self):
        if not self.form.editIdJasa.text().strip():
            QMessageBox.information(None,"Informasi","ID Jasa belum di isi")
            self.form.editIdJasa.setFocus()
        elif not self.form.editJenis.text().strip():
            QMessageBox.information(None,"Informasi","Jenis Laundry belum di isi")
            self.form.editJenis.setFocus()
        elif not self.form.editHarga.text().strip():
            QMessageBox.information(None,"Informasi","Harga belum di isi")
            self.form.editHarga.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdJasa.text()
                tempJenis = self.form.editJenis.text()
                tempHarga = self.form.editHarga.text()
                tempKeterangan = self.form.editKeterangan.text()
                self.crud.simpanJasaLaundry(tempID, tempJenis, tempHarga, tempKeterangan)
                self.tampilDataJasa()
            else:
                pass

    def doUbahJasa(self):
        if not self.form.editIdJasa.text().strip():
            QMessageBox.information(None,"Informasi","ID Jasa belum di isi. Klik data dari tabel.")
            self.form.editIdJasa.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdJasa.text()
                tempJenis = self.form.editJenis.text()
                tempHarga = self.form.editHarga.text()
                tempKeterangan = self.form.editKeterangan.text()
                self.crud.ubahJasaLaundry(tempID, tempJenis, tempHarga, tempKeterangan)
                self.tampilDataJasa()
            else:
                pass

    def doHapusJasa(self):
        if not self.form.editIdJasa.text().strip():
            QMessageBox.information(None,"Informasi","ID Jasa belum di isi. Klik data dari tabel.")
            self.form.editIdJasa.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdJasa.text()
                self.crud.hapusJasaLaundry(tempID)
                self.tampilDataJasa()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataJasa(self):
        baris = self.crud.dataJasaLaundry()
        self.form.tabelJasa.setRowCount(0)
        for r in baris:
            i = self.form.tabelJasa.rowCount()
            self.form.tabelJasa.insertRow(i)
            self.form.tabelJasa.setItem(i,0, QTableWidgetItem(str(r["id_jasa"])))
            self.form.tabelJasa.setItem(i,1, QTableWidgetItem(r["jns_laundry"]))
            self.form.tabelJasa.setItem(i,2, QTableWidgetItem(r["harga_laundry"]))
            self.form.tabelJasa.setItem(i,3, QTableWidgetItem(r["keterangan"]))
    def doCariJasa(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariJasaLaundry(cari)
        self.form.tabelJasa.setRowCount(0)
        for r in baris:
            i = self.form.tabelJasa.rowCount()
            self.form.tabelJasa.insertRow(i)
            self.form.tabelJasa.setItem(i,0, QTableWidgetItem(str(r["id_jasa"])))
            self.form.tabelJasa.setItem(i,1, QTableWidgetItem(r["jns_laundry"]))
            self.form.tabelJasa.setItem(i,2, QTableWidgetItem(r["harga_laundry"]))
            self.form.tabelJasa.setItem(i,3, QTableWidgetItem(r["keterangan"]))



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = jasalaundry()
    widget.show()
    sys.exit(app.exec())
