-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 12, 2025 at 05:42 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `visual3_2310010386`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `id_admin` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `alamat` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`id_admin`, `username`, `password`, `alamat`) VALUES
(1, 'admin', 'admin123', 'Kantor Laundry, Jl. Merdeka 1'),
(2, 'budi', 'budi123', 'Jl. Kenanga No. 10'),
(3, 'susan', 'susan123', 'Jl. Melati No. 5');

-- --------------------------------------------------------

--
-- Table structure for table `berita`
--

CREATE TABLE `berita` (
  `id_berita` int(11) NOT NULL,
  `id_admin` int(11) NOT NULL,
  `judul_berita` varchar(255) NOT NULL,
  `isi_berita` varchar(1000) NOT NULL,
  `tgl_posting` varchar(25) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `berita`
--

INSERT INTO `berita` (`id_berita`, `id_admin`, `judul_berita`, `isi_berita`, `tgl_posting`) VALUES
(1, 1, 'Promo Lebaran!', 'Diskon 20% untuk cuci Bed Cover selama bulan Ramadhan.', '2025-10-10'),
(2, 1, 'Tutup Tahun Baru', 'Kami akan tutup pada tanggal 1 Januari. Selamat Tahun Baru!', '2025-12-30'),
(3, 1, 'Promo', 'Diskon', '2025-10-01');

-- --------------------------------------------------------

--
-- Table structure for table `biaya_antar_jemput`
--

CREATE TABLE `biaya_antar_jemput` (
  `id_biaya` int(11) NOT NULL,
  `daerah` varchar(100) NOT NULL,
  `biaya` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `biaya_antar_jemput`
--

INSERT INTO `biaya_antar_jemput` (`id_biaya`, `daerah`, `biaya`) VALUES
(1, 'Kisaran Timur', '5000'),
(2, 'Kisaran Barat', '7000'),
(3, 'Kisaran Kota', '3000'),
(4, 'Kisaran Selatan', '2000');

-- --------------------------------------------------------

--
-- Table structure for table `jasa_laundry`
--

CREATE TABLE `jasa_laundry` (
  `id_jasa` int(11) NOT NULL,
  `jns_laundry` varchar(100) NOT NULL,
  `harga_laundry` varchar(20) NOT NULL,
  `keterangan` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `jasa_laundry`
--

INSERT INTO `jasa_laundry` (`id_jasa`, `jns_laundry`, `harga_laundry`, `keterangan`) VALUES
(1, 'Cuci Kering Lipat (Kiloan)', '7000', 'Per kg, 2 hari'),
(2, 'Cuci Setrika (Kiloan)', '10000', 'Per kg, 3 hari'),
(3, 'Setrika Saja (Kiloan)', '5000', 'Per kg, 1 hari'),
(4, 'Bed Cover (Satuan)', '25000', 'Per buah, 3 hari');

-- --------------------------------------------------------

--
-- Table structure for table `pemesanan`
--

CREATE TABLE `pemesanan` (
  `no_pemesanan` varchar(20) NOT NULL,
  `id_admin` int(11) NOT NULL,
  `id_jasa` int(11) NOT NULL,
  `total_biaya` varchar(20) NOT NULL,
  `status_laundry` varchar(10) NOT NULL DEFAULT 'Baru' COMMENT 'Baru, Dicuci, Selesai'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pemesanan`
--

INSERT INTO `pemesanan` (`no_pemesanan`, `id_admin`, `id_jasa`, `total_biaya`, `status_laundry`) VALUES
('PL-001', 2, 2, '50000', 'Selesai'),
('PL-002', 3, 4, '23000', 'Dicuci'),
('PL-003', 2, 1, '21000', 'Baru');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`id_admin`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `berita`
--
ALTER TABLE `berita`
  ADD PRIMARY KEY (`id_berita`),
  ADD KEY `id_admin` (`id_admin`);

--
-- Indexes for table `biaya_antar_jemput`
--
ALTER TABLE `biaya_antar_jemput`
  ADD PRIMARY KEY (`id_biaya`);

--
-- Indexes for table `jasa_laundry`
--
ALTER TABLE `jasa_laundry`
  ADD PRIMARY KEY (`id_jasa`);

--
-- Indexes for table `pemesanan`
--
ALTER TABLE `pemesanan`
  ADD PRIMARY KEY (`no_pemesanan`),
  ADD KEY `id_admin` (`id_admin`),
  ADD KEY `id_jasa` (`id_jasa`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin`
--
ALTER TABLE `admin`
  MODIFY `id_admin` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `berita`
--
ALTER TABLE `berita`
  MODIFY `id_berita` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `biaya_antar_jemput`
--
ALTER TABLE `biaya_antar_jemput`
  MODIFY `id_biaya` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `jasa_laundry`
--
ALTER TABLE `jasa_laundry`
  MODIFY `id_jasa` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `berita`
--
ALTER TABLE `berita`
  ADD CONSTRAINT `berita_ibfk_1` FOREIGN KEY (`id_admin`) REFERENCES `admin` (`id_admin`);

--
-- Constraints for table `pemesanan`
--
ALTER TABLE `pemesanan`
  ADD CONSTRAINT `pemesanan_ibfk_1` FOREIGN KEY (`id_admin`) REFERENCES `admin` (`id_admin`),
  ADD CONSTRAINT `pemesanan_ibfk_2` FOREIGN KEY (`id_jasa`) REFERENCES `jasa_laundry` (`id_jasa`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
