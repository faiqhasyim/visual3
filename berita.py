import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class berita(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_file = QFile("berita.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.form.btnSimpan.clicked.connect(self.doSimpanBerita)
        self.form.btnUbah.clicked.connect(self.doUbahBerita)
        self.form.btnHapus.clicked.connect(self.doHapusBerita)
        self.form.editCari.textChanged.connect(self.doCariBerita)
        self.form.tabelBerita.itemClicked.connect(self.doTabelKlik)

        self.tampilDataBerita()

    def doSimpanBerita(self):
        if not self.form.editIdBerita.text().strip():
            QMessageBox.information(None,"Informasi","ID Berita belum di isi")
            self.form.editIdBerita.setFocus()
        elif not self.form.editIdAdminFK.text().strip():
            QMessageBox.information(None,"Informasi","ID Admin belum di isi")
            self.form.editIdAdminFK.setFocus()
        elif not self.form.editJudul.text().strip():
            QMessageBox.information(None,"Informasi","Judul Berita belum di isi")
            self.form.editJudul.setFocus()
        elif not self.form.editIsi.text().strip():
            QMessageBox.information(None,"Informasi","Isi Berita belum di isi")
            self.form.editIsi.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBerita.text()
                tempIdAdmin = self.form.editIdAdminFK.text()
                tempJudul = self.form.editJudul.text()
                tempIsi = self.form.editIsi.text()
                tempTgl = self.form.editTanggal.text()
                self.crud.simpanBerita(tempID, tempIdAdmin, tempJudul, tempIsi, tempTgl)
                self.tampilDataBerita()
            else:
                pass

    def doUbahBerita(self):
        if not self.form.editIdBerita.text().strip():
            QMessageBox.information(None,"Informasi","ID Berita belum di isi. Klik data dari tabel.")
            self.form.editIdBerita.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBerita.text()
                tempIdAdmin = self.form.editIdAdminFK.text()
                tempJudul = self.form.editJudul.text()
                tempIsi = self.form.editIsi.text()
                tempTgl = self.form.editTanggal.text()
                self.crud.ubahBerita(tempID, tempIdAdmin, tempJudul, tempIsi, tempTgl)
                self.tampilDataBerita()
            else:
                pass

    def doHapusBerita(self):
        if not self.form.editIdBerita.text().strip():
            QMessageBox.information(None,"Informasi","ID Berita belum di isi. Klik data dari tabel.")
            self.form.editIdBerita.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdBerita.text()
                self.crud.hapusBerita(tempID)
                self.tampilDataBerita()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataBerita(self):
        baris = self.crud.dataBerita()
        self.form.tabelBerita.setRowCount(0)
        for r in baris:
            i = self.form.tabelBerita.rowCount()
            self.form.tabelBerita.insertRow(i)
            self.form.tabelBerita.setItem(i,0, QTableWidgetItem(str(r["id_berita"])))
            self.form.tabelBerita.setItem(i,1, QTableWidgetItem(str(r["id_admin"])))
            self.form.tabelBerita.setItem(i,2, QTableWidgetItem(r["judul_berita"]))
            self.form.tabelBerita.setItem(i,3, QTableWidgetItem(r["isi_berita"]))
            self.form.tabelBerita.setItem(i,4, QTableWidgetItem(r["tgl_posting"]))

        self.bersihkanForm()

    def doCariBerita(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariBerita(cari)
        self.form.tabelBerita.setRowCount(0)
        for r in baris:
            i = self.form.tabelBerita.rowCount()
            self.form.tabelBerita.insertRow(i)
            self.form.tabelBerita.setItem(i,0, QTableWidgetItem(str(r["id_berita"])))
            self.form.tabelBerita.setItem(i,1, QTableWidgetItem(str(r["id_admin"])))
            self.form.tabelBerita.setItem(i,2, QTableWidgetItem(r["judul_berita"]))
            self.form.tabelBerita.setItem(i,3, QTableWidgetItem(r["isi_berita"]))
            self.form.tabelBerita.setItem(i,4, QTableWidgetItem(r["tgl_posting"]))

    def bersihkanForm(self):
        self.form.editIdBerita.clear()
        self.form.editIdAdminFK.clear()
        self.form.editJudul.clear()
        self.form.editIsi.clear()
        self.form.editTanggal.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_berita = self.form.tabelBerita.item(row, 0).text()
        id_admin = self.form.tabelBerita.item(row, 1).text()
        judul_berita = self.form.tabelBerita.item(row, 2).text()
        isi_berita = self.form.tabelBerita.item(row, 3).text()
        tgl_posting = self.form.tabelBerita.item(row, 4).text()

        self.form.editIdBerita.setText(id_berita)
        self.form.editIdAdminFK.setText(id_admin)
        self.form.editJudul.setText(judul_berita)
        self.form.editIsi.setText(isi_berita)
        self.form.editTanggal.setText(tgl_posting)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Panggil class 'berita'
    widget = berita()
    widget.show()
    sys.exit(app.exec())
