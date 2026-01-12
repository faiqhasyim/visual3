import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class admin(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("admin.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.form = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.form.btnSimpan.clicked.connect(self.doSimpanAdmin)
        self.form.btnUbah.clicked.connect(self.doUbahAdmin)
        self.form.btnHapus.clicked.connect(self.doHapusAdmin)
        self.form.editCari.textChanged.connect(self.doCariAdmin)
        self.form.tabelAdmin.itemClicked.connect(self.doTabelKlik)

        self.tampilDataAdmin()

    def doSimpanAdmin(self):
        if not self.form.editIdAdmin.text().strip():
            QMessageBox.information(None,"Informasi","ID Admin belum di isi")
            self.form.editIdAdmin.setFocus()
        elif not self.form.editUsername.text().strip():
            QMessageBox.information(None,"Informasi","Username belum di isi")
            self.form.editUsername.setFocus()
        elif not self.form.editPassword.text().strip():
            QMessageBox.information(None,"Informasi","Password belum di isi")
            self.form.editPassword.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Simpan Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdAdmin.text()
                tempUsername = self.form.editUsername.text()
                tempPassword = self.form.editPassword.text()
                tempAlamat = self.form.editAlamat.text()
                self.crud.simpanAdmin(tempID, tempUsername, tempPassword, tempAlamat)
                self.tampilDataAdmin()
                self.bersihkanForm()
            else:
                pass

    def doUbahAdmin(self):
        if not self.form.editIdAdmin.text().strip():
            QMessageBox.information(None,"Informasi","ID Admin belum di isi. Klik data dari tabel.")
            self.form.editIdAdmin.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Ubah","Ubah Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdAdmin.text()
                tempUsername = self.form.editUsername.text()
                tempPassword = self.form.editPassword.text()
                tempAlamat = self.form.editAlamat.text()
                self.crud.ubahAdmin(tempID, tempUsername, tempPassword, tempAlamat)
                self.tampilDataAdmin()
                self.bersihkanForm()
            else:
                pass

    def doHapusAdmin(self):
        if not self.form.editIdAdmin.text().strip():
            QMessageBox.information(None,"Informasi","ID Admin belum di isi. Klik data dari tabel.")
            self.form.editIdAdmin.setFocus()
        else:
            pesan = QMessageBox.information(None, "Konfirmasi Hapus","Hapus Data?", QMessageBox.Yes | QMessageBox.No)
            if pesan == QMessageBox.Yes:
                tempID = self.form.editIdAdmin.text()
                self.crud.hapusAdmin(tempID)
                self.tampilDataAdmin()
                self.bersihkanForm()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            else:
                pass

    def tampilDataAdmin(self):
        baris = self.crud.dataAdmin()
        self.form.tabelAdmin.setRowCount(0)
        for r in baris:
            i = self.form.tabelAdmin.rowCount()
            self.form.tabelAdmin.insertRow(i)
            self.form.tabelAdmin.setItem(i,0, QTableWidgetItem(str(r["id_admin"])))
            self.form.tabelAdmin.setItem(i,1, QTableWidgetItem(r["username"]))
            self.form.tabelAdmin.setItem(i,2, QTableWidgetItem(r["password"]))
            self.form.tabelAdmin.setItem(i,3, QTableWidgetItem(r["alamat"]))

        self.bersihkanForm()

    def doCariAdmin(self):
        cari = self.form.editCari.text()
        baris = self.crud.cariAdmin(cari)
        self.form.tabelAdmin.setRowCount(0)
        for r in baris:
            i = self.form.tabelAdmin.rowCount()
            self.form.tabelAdmin.insertRow(i)
            self.form.tabelAdmin.setItem(i,0, QTableWidgetItem(str(r["id_admin"])))
            self.form.tabelAdmin.setItem(i,1, QTableWidgetItem(r["username"]))
            self.form.tabelAdmin.setItem(i,2, QTableWidgetItem(r["password"]))
            self.form.tabelAdmin.setItem(i,3, QTableWidgetItem(r["alamat"]))

    def bersihkanForm(self):
        self.form.editIdAdmin.clear()
        self.form.editUsername.clear()
        self.form.editPassword.clear()
        self.form.editAlamat.clear()

    def doTabelKlik(self, item):
        row = item.row()
        id_admin = self.form.tabelAdmin.item(row, 0).text()
        username = self.form.tabelAdmin.item(row, 1).text()
        password = self.form.tabelAdmin.item(row, 2).text()
        alamat = self.form.tabelAdmin.item(row, 3).text()
        self.form.editIdAdmin.setText(id_admin)
        self.form.editUsername.setText(username)
        self.form.editPassword.setText(password)
        self.form.editAlamat.setText(alamat)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Panggil class 'admin'
    widget = admin()
    widget.show()
    sys.exit(app.exec())
