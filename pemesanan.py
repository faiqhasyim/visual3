import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class pemesanan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_file = QFile("pemesanan.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()
        self.crud = my_cruddb()
        self.form.btnSimpan.clicked.connect(self.doSimpanPemesanan)
        self.form.btnUbah.clicked.connect(self.doUbahPemesanan)
        self.form.btnHapus.clicked.connect(self.doHapusPemesanan)
        self.form.editCari.textChanged.connect(self.doCariPemesanan)
        self.form.tabelPemesanan.itemClicked.connect(self.doTabelKlik)
        self.tampilDataPemesanan()

    def doSimpanPemesanan(self):
        if not self.form.editNoPemesanan.text().strip():
            QMessageBox.information(None,"Informasi","No Pemesanan belum di isi")
            self.form.editNoPemesanan.setFocus()
        elif not self.form.editIdAdminFK.text().strip():
            QMessageBox.information(None,"Informasi","ID Admin belum di isi")
            self.form.editIdAdminFK.setFocus()
        elif not self.form.editIdJasaFK.text().strip():
            QMessageBox.information(None,"Informasi","ID Jasa belum di isi")
            self.form.editIdJasaFK.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempNo = self.form.editNoPemesanan.text()
                tempIdAdmin = self.form.editIdAdminFK.text()
                tempIdJasa = self.form.editIdJasaFK.text()
                tempTotal = self.form.editTotalBiaya.text()
                tempStatus = self.form.editStatus.text()
                self.crud.simpanPemesanan(tempNo, tempIdAdmin, tempIdJasa, tempTotal, tempStatus)
                self.tampilDataPemesanan()
            else:
                pass

    def doUbahPemesanan(self):
        if not self.form.editNoPemesanan.text().strip():
            QMessageBox.information(None,"Informasi","No Pemesanan belum di isi. Klik data dari tabel.")
            self.form.editNoPemesanan.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempNo = self.form.editNoPemesanan.text()
                tempIdAdmin = self.form.editIdAdminFK.text()
                tempIdJasa = self.form.editIdJasaFK.text()
                tempTotal = self.form.editTotalBiaya.text()
                tempStatus = self.form.editStatus.text()
                self.crud.ubahPemesanan(tempNo, tempIdAdmin, tempIdJasa, tempTotal, tempStatus)
                self.tampilDataPemesanan()
            else:
                pass

    def doHapusPemesanan(self):
        if not self.form.editNoPemesanan.text().strip():
            QMessageBox.information(None,"Informasi","No Pemesanan belum di isi. Klik data dari tabel.")
            self.form.editNoPemesanan.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempNo = self.form.editNoPemesanan.text()
                self.crud.hapusPemesanan(tempNo)
                self.tampilDataPemesanan()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataPemesanan(self):
        baris = self.crud.dataPemesanan()
        self.form.tabelPemesanan.setRowCount(0)
        for r in baris:
            i = self.form.tabelPemesanan.rowCount()
            self.form.tabelPemesanan.insertRow(i)
            self.form.tabelPemesanan.setItem(i,0, QTableWidgetItem(r["no_pemesanan"]))
            self.form.tabelPemesanan.setItem(i,1, QTableWidgetItem(str(r["id_admin"])))
            self.form.tabelPemesanan.setItem(i,2, QTableWidgetItem(str(r["id_jasa"])))
            self.form.tabelPemesanan.setItem(i,3, QTableWidgetItem(r["total_biaya"]))
            self.form.tabelPemesanan.setItem(i,4, QTableWidgetItem(r["status_laundry"]))

        self.bersihkanForm()

    def doCariPemesanan(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariPemesanan(cari)
        self.form.tabelPemesanan.setRowCount(0)
        for r in baris:
            i = self.form.tabelPemesanan.rowCount()
            self.form.tabelPemesanan.insertRow(i)
            self.form.tabelPemesanan.setItem(i,0, QTableWidgetItem(r["no_pemesanan"]))
            self.form.tabelPemesanan.setItem(i,1, QTableWidgetItem(str(r["id_admin"])))
            self.form.tabelPemesanan.setItem(i,2, QTableWidgetItem(str(r["id_jasa"])))
            self.form.tabelPemesanan.setItem(i,3, QTableWidgetItem(r["total_biaya"]))
            self.form.tabelPemesanan.setItem(i,4, QTableWidgetItem(r["status_laundry"]))

    def bersihkanForm(self):
        self.form.editNoPemesanan.clear()
        self.form.editIdAdminFK.clear()
        self.form.editIdJasaFK.clear()
        self.form.editTotalBiaya.clear()
        self.form.editStatus.clear()

    def doTabelKlik(self, item):
        row = item.row()
        no_pemesanan = self.form.tabelPemesanan.item(row, 0).text()
        id_admin = self.form.tabelPemesanan.item(row, 1).text()
        id_jasa = self.form.tabelPemesanan.item(row, 2).text()
        total_biaya = self.form.tabelPemesanan.item(row, 3).text()
        status_laundry = self.form.tabelPemesanan.item(row, 4).text()

        self.form.editNoPemesanan.setText(no_pemesanan)
        self.form.editIdAdminFK.setText(id_admin)
        self.form.editIdJasaFK.setText(id_jasa)
        self.form.editTotalBiaya.setText(total_biaya)
        self.form.editStatus.setText(status_laundry)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = pemesanan()
    widget.show()
    sys.exit(app.exec())
