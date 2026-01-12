import mysql.connector

class my_cruddb:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'visual3_2310010386'
        )
    def simpanAdmin(self, id, username, password, alamat):
        alamat_db = self.conn.cursor()
        alamat_db.execute("INSERT INTO admin (id_admin, username, password, alamat) VALUES (%s, %s, %s, %s)",
                          (id, username, password, alamat))
        self.conn.commit()
        alamat_db.close()

    def ubahAdmin(self, id, username, password, alamat):
        alamat_db = self.conn.cursor()
        alamat_db.execute("UPDATE admin SET username=%s, password=%s, alamat=%s WHERE id_admin=%s",
                          (username, password, alamat, id))
        self.conn.commit()
        alamat_db.close()

    def hapusAdmin(self, id):
        alamat_db = self.conn.cursor()
        alamat_db.execute("DELETE FROM admin WHERE id_admin=%s", (id,))
        self.conn.commit()
        alamat_db.close()

    def dataAdmin(self):
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute("SELECT * FROM admin ORDER BY id_admin ASC")
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def cariAdmin(self, param):
        sql = "SELECT * FROM admin WHERE id_admin LIKE %s OR username LIKE %s OR alamat LIKE %s"
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def simpanJasaLaundry(self, id, jns_laundry, harga, keterangan):
        alamat_db = self.conn.cursor()
        alamat_db.execute("INSERT INTO jasa_laundry (id_jasa, jns_laundry, harga_laundry, keterangan) VALUES (%s, %s, %s, %s)",
                          (id, jns_laundry, harga, keterangan))
        self.conn.commit()
        alamat_db.close()

    def ubahJasaLaundry(self, id, jns_laundry, harga, keterangan):
        alamat_db = self.conn.cursor()
        alamat_db.execute("UPDATE jasa_laundry SET jns_laundry=%s, harga_laundry=%s, keterangan=%s WHERE id_jasa=%s",
                          (jns_laundry, harga, keterangan, id))
        self.conn.commit()
        alamat_db.close()

    def hapusJasaLaundry(self, id):
        alamat_db = self.conn.cursor()
        alamat_db.execute("DELETE FROM jasa_laundry WHERE id_jasa=%s", (id,))
        self.conn.commit()
        alamat_db.close()

    def dataJasaLaundry(self):
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute("SELECT * FROM jasa_laundry ORDER BY id_jasa ASC")
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def cariJasaLaundry(self, param):
        sql = "SELECT * FROM jasa_laundry WHERE id_jasa LIKE %s OR jns_laundry LIKE %s OR harga_laundry LIKE %s OR keterangan LIKE %s"
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def simpanBiayaAntar(self, id, daerah, biaya):
        alamat_db = self.conn.cursor()
        alamat_db.execute("INSERT INTO biaya_antar_jemput (id_biaya, daerah, biaya) VALUES (%s, %s, %s)",
                          (id, daerah, biaya))
        self.conn.commit()
        alamat_db.close()

    def ubahBiayaAntar(self, id, daerah, biaya):
        alamat_db = self.conn.cursor()
        alamat_db.execute("UPDATE biaya_antar_jemput SET daerah=%s, biaya=%s WHERE id_biaya=%s",
                          (daerah, biaya, id))
        self.conn.commit()
        alamat_db.close()

    def hapusBiayaAntar(self, id):
        alamat_db = self.conn.cursor()
        alamat_db.execute("DELETE FROM biaya_antar_jemput WHERE id_biaya=%s", (id,))
        self.conn.commit()
        alamat_db.close()

    def dataBiayaAntar(self):
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute("SELECT * FROM biaya_antar_jemput ORDER BY id_biaya ASC")
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def cariBiayaAntar(self, param):
        sql = "SELECT * FROM biaya_antar_jemput WHERE id_biaya LIKE %s OR daerah LIKE %s OR biaya LIKE %s"
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def simpanPemesanan(self, no_pemesanan, id_admin, id_jasa, total_biaya, status_laundry):
        alamat_db = self.conn.cursor()
        alamat_db.execute("INSERT INTO pemesanan (no_pemesanan, id_admin, id_jasa, total_biaya, status_laundry) VALUES (%s, %s, %s, %s, %s)",
                          (no_pemesanan, id_admin, id_jasa, total_biaya, status_laundry))
        self.conn.commit()
        alamat_db.close()

    def ubahPemesanan(self, no_pemesanan, id_admin, id_jasa, total_biaya, status_laundry):
        alamat_db = self.conn.cursor()
        alamat_db.execute("UPDATE pemesanan SET id_admin=%s, id_jasa=%s, total_biaya=%s, status_laundry=%s WHERE no_pemesanan=%s",
                          (id_admin, id_jasa, total_biaya, status_laundry, no_pemesanan))
        self.conn.commit()
        alamat_db.close()

    def hapusPemesanan(self, no_pemesanan):
        alamat_db = self.conn.cursor()
        alamat_db.execute("DELETE FROM pemesanan WHERE no_pemesanan=%s", (no_pemesanan,))
        self.conn.commit()
        alamat_db.close()

    def dataPemesanan(self):
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute("SELECT * FROM pemesanan ORDER BY no_pemesanan ASC")
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def cariPemesanan(self, param):
        sql = "SELECT * FROM pemesanan WHERE no_pemesanan LIKE %s OR id_admin LIKE %s OR id_jasa LIKE %s OR total_biaya LIKE %s OR status_laundry LIKE %s"
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def simpanBerita(self, id, id_admin, judul, isi, tgl_posting):
        alamat_db = self.conn.cursor()
        alamat_db.execute("INSERT INTO berita (id_berita, id_admin, judul_berita, isi_berita, tgl_posting) VALUES (%s, %s, %s, %s, %s)",
                          (id, id_admin, judul, isi, tgl_posting))
        self.conn.commit()
        alamat_db.close()

    def ubahBerita(self, id, id_admin, judul, isi, tgl_posting):
        alamat_db = self.conn.cursor()
        alamat_db.execute("UPDATE berita SET id_admin=%s, judul_berita=%s, isi_berita=%s, tgl_posting=%s WHERE id_berita=%s",
                          (id_admin, judul, isi, tgl_posting, id))
        self.conn.commit()
        alamat_db.close()

    def hapusBerita(self, id):
        alamat_db = self.conn.cursor()
        alamat_db.execute("DELETE FROM berita WHERE id_berita=%s", (id,))
        self.conn.commit()
        alamat_db.close()

    def dataBerita(self):
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute("SELECT * FROM berita ORDER BY id_berita ASC")
        record = alamat_db.fetchall()
        alamat_db.close()
        return record

    def cariBerita(self, param):
        sql = "SELECT * FROM berita WHERE id_berita LIKE %s OR id_admin LIKE %s OR judul_berita LIKE %s OR isi_berita LIKE %s OR tgl_posting LIKE %s"
        alamat_db = self.conn.cursor(dictionary = True)
        alamat_db.execute(sql, [f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat_db.fetchall()
        alamat_db.close()
        return record
