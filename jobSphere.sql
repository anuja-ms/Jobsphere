-- phpMyAdmin SQL Dump
-- version 5.1.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Mar 21, 2025 at 06:43 PM
-- Server version: 5.7.36
-- PHP Version: 7.4.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `jobsphere`
--

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_batch`
--

DROP TABLE IF EXISTS `adminapp_tbl_batch`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_batch` (
  `batchid` int(11) NOT NULL AUTO_INCREMENT,
  `batchname` varchar(25) NOT NULL,
  PRIMARY KEY (`batchid`)
) ENGINE=MyISAM AUTO_INCREMENT=8 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_batch`
--

INSERT INTO `adminapp_tbl_batch` (`batchid`, `batchname`) VALUES
(2, '2020-2023'),
(3, '2021-2024'),
(4, '2022-2025'),
(5, '2023-2026'),
(6, '2024-2027'),
(7, '2023-2026');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_department`
--

DROP TABLE IF EXISTS `adminapp_tbl_department`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_department` (
  `departmentid` int(11) NOT NULL AUTO_INCREMENT,
  `departmentname` varchar(25) NOT NULL,
  PRIMARY KEY (`departmentid`)
) ENGINE=MyISAM AUTO_INCREMENT=17 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_department`
--

INSERT INTO `adminapp_tbl_department` (`departmentid`, `departmentname`) VALUES
(1, 'Computer Science'),
(3, 'Commerce'),
(4, 'Management'),
(5, 'Social Work'),
(6, 'Psychology'),
(16, 'asdf');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_district`
--

DROP TABLE IF EXISTS `adminapp_tbl_district`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_district` (
  `districtid` int(11) NOT NULL AUTO_INCREMENT,
  `districtname` varchar(25) NOT NULL,
  PRIMARY KEY (`districtid`)
) ENGINE=MyISAM AUTO_INCREMENT=21 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_district`
--

INSERT INTO `adminapp_tbl_district` (`districtid`, `districtname`) VALUES
(5, 'kollamm'),
(4, 'Thiruvananthapuram'),
(6, 'Pathanamthitta'),
(7, 'Alappuzha'),
(8, 'Kottayam'),
(9, 'Idukki'),
(10, 'Ernakulam'),
(11, 'Thrissur'),
(12, 'Palakkad'),
(13, ' Malappuram'),
(14, 'Kozhikode'),
(15, 'Wayanad'),
(16, 'Kannur'),
(17, 'Kasaragod.');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_location`
--

DROP TABLE IF EXISTS `adminapp_tbl_location`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_location` (
  `locationid` int(11) NOT NULL AUTO_INCREMENT,
  `locationname` varchar(25) NOT NULL,
  `districtid_id` int(11) NOT NULL,
  PRIMARY KEY (`locationid`),
  KEY `Adminapp_tbl_location_districtid_id_3bf5a552` (`districtid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=53 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_location`
--

INSERT INTO `adminapp_tbl_location` (`locationid`, `locationname`, `districtid_id`) VALUES
(5, 'Kaaliyaar', 9),
(2, 'Mangattukavala', 9),
(4, 'Thodupuzha', 9),
(6, 'Muthalakodam', 9),
(7, 'Bank junction', 10),
(8, 'edapally', 10),
(10, 'Elampalloor', 5),
(11, 'Chavara', 5),
(12, 'Paravur', 5),
(13, 'Perinad', 5),
(14, 'Varkala', 4),
(15, 'Neyyantinkara', 4),
(16, 'Attingal', 4),
(17, 'Adoor', 6),
(18, 'Panthalam', 6),
(19, 'Thiruvalla', 6),
(20, 'Haripad', 7),
(21, 'Mavelikara', 7),
(22, 'Kuttanad', 7),
(23, 'Cherthala', 7),
(24, 'Pala', 8),
(25, 'Thavalakuzhy', 8),
(26, 'Vaikom', 8),
(27, 'Ettumanoor', 8),
(28, 'Kakkanad', 10),
(29, 'Kacherithazham', 10),
(30, 'Guruvayoor', 11),
(31, 'Chalakudy', 11),
(32, 'irinjalakuda', 11),
(33, 'Pattamby', 12),
(34, 'Ottapalam', 12),
(35, 'Chittur', 12),
(36, 'Kondotty', 13),
(37, 'Tirur', 13),
(38, 'Kottakal', 13),
(39, 'Nilambur', 13),
(40, 'Thiruvambadi', 14),
(41, 'koyilandy', 14),
(42, 'Beypore', 14),
(43, 'Kalpetta', 15),
(44, 'Sulthanbatheri', 15),
(45, 'Mananthavady', 15),
(46, 'Thalassery', 16),
(47, 'Mattanur', 16),
(48, 'Iritty', 16),
(49, 'Upala', 17),
(50, 'Nileshwar', 17),
(51, 'Adoor', 17),
(52, 'kanjikuzhy', 9);

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_program`
--

DROP TABLE IF EXISTS `adminapp_tbl_program`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_program` (
  `programid` int(11) NOT NULL AUTO_INCREMENT,
  `programname` varchar(25) NOT NULL,
  `departmentid_id` int(11) NOT NULL,
  PRIMARY KEY (`programid`),
  KEY `Adminapp_tbl_program_departmentid_id_075acd0b` (`departmentid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=18 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_program`
--

INSERT INTO `adminapp_tbl_program` (`programid`, `programname`, `departmentid_id`) VALUES
(16, 'MCA', 1),
(15, 'BCA', 1),
(3, 'B.COM', 3),
(4, 'M.COM', 3),
(5, 'BBA', 4),
(6, 'MBA', 4),
(7, 'BSW', 5),
(8, 'MSW', 5),
(9, 'BSC.PSYCHOLOGY', 6),
(10, 'MSC.PSYCHOLOGY', 6),
(17, 'IMCA', 1);

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_request`
--

DROP TABLE IF EXISTS `adminapp_tbl_request`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_request` (
  `requestid` int(11) NOT NULL AUTO_INCREMENT,
  `requestdate` date NOT NULL,
  `studentno` int(11) NOT NULL,
  `status` varchar(25) NOT NULL,
  `batchid_id` int(11) NOT NULL,
  `jobid_id` int(11) NOT NULL,
  `programid_id` int(11) NOT NULL,
  PRIMARY KEY (`requestid`),
  KEY `Adminapp_tbl_request_batchid_id_e91fa9c7` (`batchid_id`),
  KEY `Adminapp_tbl_request_jobid_id_f34d9470` (`jobid_id`),
  KEY `Adminapp_tbl_request_programid_id_2af52f8d` (`programid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=34 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_request`
--

INSERT INTO `adminapp_tbl_request` (`requestid`, `requestdate`, `studentno`, `status`, `batchid_id`, `jobid_id`, `programid_id`) VALUES
(33, '2025-03-20', 2, 'completed', 4, 23, 15),
(32, '2025-03-20', 2, 'requested', 4, 22, 15),
(31, '2025-03-20', 2, 'Assigned', 4, 23, 3),
(30, '2025-03-19', 3, 'completed', 4, 25, 15),
(29, '2025-03-19', 3, 'completed', 4, 23, 15),
(28, '2025-03-18', 4, 'completed', 4, 24, 5),
(27, '2025-03-18', 4, 'completed', 4, 25, 3),
(26, '2025-03-18', 2, 'completed', 4, 23, 3),
(25, '2025-03-12', 2, 'completed', 4, 25, 15),
(24, '2025-03-11', 1, 'Assigned', 4, 19, 3),
(23, '2025-03-11', 3, 'Assigned', 4, 18, 3),
(22, '2025-03-04', 3, 'completed', 4, 24, 15),
(21, '2025-03-03', 3, 'completed', 4, 23, 15);

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_scheduledetails`
--

DROP TABLE IF EXISTS `adminapp_tbl_scheduledetails`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_scheduledetails` (
  `scheduleid` int(11) NOT NULL AUTO_INCREMENT,
  `scheduledate` date NOT NULL,
  `stages` varchar(50) NOT NULL,
  `status` varchar(25) NOT NULL,
  `requestid_id` int(11) NOT NULL,
  PRIMARY KEY (`scheduleid`),
  KEY `Adminapp_tbl_scheduledetails_requestid_id_afc66c1a` (`requestid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=44 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_scheduledetails`
--

INSERT INTO `adminapp_tbl_scheduledetails` (`scheduleid`, `scheduledate`, `stages`, `status`, `requestid_id`) VALUES
(25, '2025-03-19', 'aptitude_technical', 'completed', 26),
(24, '2025-03-28', 'completed', 'scheduled', 25),
(23, '2025-03-20', 'interview', 'completed', 25),
(22, '2025-03-20', 'aptitude', 'completed', 25),
(21, '2025-03-28', 'aptitude', 'completed', 21),
(20, '2025-03-12', 'aptitude', 'scheduled', 24),
(19, '2025-03-27', 'completed', 'scheduled', 22),
(18, '2025-03-12', 'interview', 'completed', 22),
(17, '2025-03-05', 'aptitude', 'completed', 22),
(26, '2025-03-19', 'interview', 'completed', 26),
(27, '2025-03-26', 'completed', 'scheduled', 26),
(28, '2025-03-27', 'aptitude_technical', 'completed', 27),
(29, '2025-03-28', 'hr', 'completed', 27),
(30, '2025-03-28', 'completed', 'scheduled', 27),
(31, '2025-03-27', 'completed', 'scheduled', 28),
(34, '2025-03-20', 'aptitude_technical', 'completed', 29),
(35, '2025-03-21', 'technical_hr', 'completed', 29),
(36, '2025-03-20', 'completed', 'completed', 29),
(37, '2025-03-21', 'hr', 'scheduled', 29),
(38, '2025-03-20', 'aptitude_technical', 'completed', 30),
(39, '2025-03-20', 'aptitude', 'completed', 30),
(40, '2025-03-28', 'completed', 'scheduled', 30),
(41, '2025-03-21', 'aptitude_technical', 'completed', 33),
(42, '2025-03-28', 'hr', 'completed', 33),
(43, '2025-03-28', 'completed', 'scheduled', 33);

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_student`
--

DROP TABLE IF EXISTS `adminapp_tbl_student`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_student` (
  `studentid` int(11) NOT NULL AUTO_INCREMENT,
  `studentname` varchar(25) NOT NULL,
  `email` varchar(50) NOT NULL,
  `phone` bigint(20) NOT NULL,
  `gender` varchar(25) NOT NULL,
  `totalmark` double NOT NULL,
  `percentage` int(11) NOT NULL,
  `resume` varchar(100) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `batchid_id` int(11) NOT NULL,
  `locationid_id` int(11) NOT NULL,
  `loginid_id` int(11) NOT NULL,
  `programid_id` int(11) NOT NULL,
  PRIMARY KEY (`studentid`),
  KEY `Adminapp_tbl_student_batchid_id_f39e835b` (`batchid_id`),
  KEY `Adminapp_tbl_student_locationid_id_b86a3620` (`locationid_id`),
  KEY `Adminapp_tbl_student_loginid_id_4ebfad62` (`loginid_id`),
  KEY `Adminapp_tbl_student_programid_id_7a0b9aa8` (`programid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=34 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_student`
--

INSERT INTO `adminapp_tbl_student` (`studentid`, `studentname`, `email`, `phone`, `gender`, `totalmark`, `percentage`, `resume`, `photo`, `batchid_id`, `locationid_id`, `loginid_id`, `programid_id`) VALUES
(12, 'Joseph Pauliii', 'josephpaull23@gmail.com', 9856237410, 'male', 806, 84, 'Sreya_krishna_d8fbGRo.jpg', 'WhatsApp_Image_2025-02-01_at_10.15.41_ccea3c62_FkYfyXr.jpg', 4, 8, 26, 15),
(13, 'aishu', 'aishu@gmail.com', 9987654532, 'female', 80, 70, 'wipro-shutterstock-1019x573_SKdpNVI.avif', 'santhisoft_Jf33jRJ.webp', 5, 7, 28, 5),
(11, 'Sreya Krishna', 'sreyakrishna2@gmail.com', 7907411485, 'female', 688, 89, '52e040fc821d75ba65553902ec61d68d_o0lIwlH.jpg', 'Sreya_krishna.jpg', 4, 2, 25, 15),
(9, 'Sivapraasd', 'sivaprasadc342@gmail.com', 9876541230, 'male', 700, 90, '52e040fc821d75ba65553902ec61d68d_AY4hwM8.jpg', 'Sivaprasad_qfBfgkO.jpg', 4, 4, 23, 15),
(10, 'Jerin Benny', 'jerinbenny23@gmail.com', 9142119014, 'male', 680, 88, '52e040fc821d75ba65553902ec61d68d_q1OubCl.jpg', 'WhatsApp_Image_2025-02-01_at_10.15.41_a715ccd5_5KIntWj.jpg', 4, 5, 24, 15),
(14, 'Jithumon Regi', 'jithumonreji26@gmail.com', 9632587410, 'Male', 800, 96, '52e040fc821d75ba65553902ec61d68d_jmXTHsc.jpg', 'WhatsApp_Image_2025-02-01_at_10.15.41_4ae89f2b_1FuJ2hP.jpg', 4, 5, 29, 16),
(15, 'Ajay Manoj', 'ajaymanoj977@gmail.com', 9630125477, 'Male', 799, 89, '52e040fc821d75ba65553902ec61d68d_pW9UkEu.jpg', 'WhatsApp_Image_2025-02-01_at_10.15.42_c503c771_N8bwOzu.jpg', 4, 2, 30, 15),
(16, 'Jithumon Regi', 'jithumonregi@gmail.com', 9874563210, 'Male', 893, 96, 'Post_Office.pdf', 'WhatsApp_Image_2025-02-01_at_10.15.41_4ae89f2b_Ac9qZp3.jpg', 4, 8, 39, 3),
(22, 'fgh', 'fjjj@gmail.com', 9878658765, 'Male', 90, 90, 'Sivaprasad_cWseVkB.jpg', 'signature_S4l1Qv1.jpg', 4, 2, 45, 7),
(21, 'fgh', 'fjjj@gmail.com', 9878658765, 'Male', 90, 90, 'Sivaprasad_KupmXVC.jpg', 'signature_TVyImoY.jpg', 4, 2, 44, 7),
(23, 'fgh', 'fjjj@gmail.com', 9878658765, 'Male', 90, 90, 'Sivaprasad_2Ot2blY.jpg', 'signature_HA2xOBA.jpg', 4, 2, 46, 7),
(24, 'cvbn', 'sdgg@gmail.com', 9961589765, 'Female', 90, 88, 'Sivaprasad_j6VkrAs.jpg', 'signature_2V5FkVW.jpg', 6, 5, 47, 16),
(26, 'fghj', 'asdf@gmail.com', 9987654323, 'Male', 90, 88, 'Sivaprasad_QT9jq9A.jpg', 'signature_uy366ls.jpg', 5, 4, 49, 6),
(29, 'Anamika R', 'anamikark2023@gmail.com', 8965412307, 'Female', 400, 89, 'sreyakrishna_Postoffice.pdf', 'IMG_2918.JPG', 4, 5, 54, 3),
(30, 'Anamika R', 'sivaprasadc342@gmail.com', 8965412307, 'Female', 400, 89, 'sreyakrishna_Postoffice_xD5rhPj.pdf', 'WhatsApp_Image_2025-02-01_at_10.15.38_e7983e9a.jpg', 4, 7, 55, 5),
(31, 'Meera Aziz', 'meeraaziz34@gmail.com', 9630741085, 'Female', 870, 95, 'Post_Office_KVGt500.pdf', 'female1.jpg', 4, 14, 56, 3),
(32, 'Gouri Vasudhev', 'gourivasudhev44@gmail.com', 9856471230, 'Female', 890, 92, '52e040fc821d75ba65553902ec61d68d_GY80P7s.jpg', 'female2.jpg', 4, 30, 57, 3),
(33, 'Asiya', 'sivaprasad@gmail', 9876543210, 'Male', 340, 45, 'sreyakrishna_Postoffice_AQbJOR6.pdf', 'female1_PwnHDjg.jpg', 4, 2, 58, 16);

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_studentschedule`
--

DROP TABLE IF EXISTS `adminapp_tbl_studentschedule`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_studentschedule` (
  `studentscheduleid` int(11) NOT NULL AUTO_INCREMENT,
  `status` varchar(25) NOT NULL,
  `requestid_id` int(11) NOT NULL,
  `scheduleid_id` int(11) DEFAULT NULL,
  `studentid_id` int(11) NOT NULL,
  PRIMARY KEY (`studentscheduleid`),
  KEY `Adminapp_studentschedule_requestid_id_372571cc` (`requestid_id`),
  KEY `Adminapp_studentschedule_scheduleid_id_3e6397b0` (`scheduleid_id`),
  KEY `Adminapp_studentschedule_studentid_id_fe88374a` (`studentid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=65 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_studentschedule`
--

INSERT INTO `adminapp_tbl_studentschedule` (`studentscheduleid`, `status`, `requestid_id`, `scheduleid_id`, `studentid_id`) VALUES
(55, 'failed', 29, 35, 11),
(54, 'passed', 29, 37, 12),
(53, 'selected', 28, 31, 30),
(52, 'selected', 27, 30, 32),
(51, 'selected', 27, 30, 31),
(50, 'selected', 27, 30, 29),
(49, 'selected', 27, 30, 16),
(48, 'selected', 26, 27, 29),
(47, 'selected', 26, 27, 16),
(46, 'selected', 25, 24, 11),
(45, 'failed', 25, 22, 12),
(41, 'selected', 22, 19, 12),
(42, 'failed', 22, 18, 11),
(43, 'failed', 22, 17, 9),
(40, 'passed', 21, 32, 10),
(39, 'failed', 21, 21, 9),
(38, 'failed', 21, NULL, 11),
(56, 'failed', 29, 34, 15),
(57, 'selected', 30, 40, 12),
(58, 'failed', 30, 39, 11),
(59, 'failed', 30, 38, 9),
(60, 'passed', 31, NULL, 16),
(61, 'passed', 31, NULL, 29),
(62, 'passed', 31, NULL, 31),
(63, 'selected', 33, 43, 12),
(64, 'failed', 33, 41, 11);

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_training`
--

DROP TABLE IF EXISTS `adminapp_tbl_training`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_training` (
  `classid` int(11) NOT NULL AUTO_INCREMENT,
  `classname` varchar(25) NOT NULL,
  `scheduldate` date NOT NULL,
  `classtype` varchar(25) NOT NULL,
  `hour` int(11) NOT NULL,
  `details` varchar(500) NOT NULL,
  `batchid_id` int(11) NOT NULL,
  `programid_id` int(11) NOT NULL,
  PRIMARY KEY (`classid`),
  KEY `Adminapp_training_batchid_id_462a0db6` (`batchid_id`),
  KEY `Adminapp_training_programid_id_65f551d3` (`programid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_training`
--

INSERT INTO `adminapp_tbl_training` (`classid`, `classname`, `scheduldate`, `classtype`, `hour`, `details`, `batchid_id`, `programid_id`) VALUES
(7, 'Python Twingter', '2025-02-28', 'Aptitude', 30, 'Class attented by Roslin Sebastin ', 7, 15),
(8, 'Communicative English', '2025-03-01', 'Interview', 5, 'Attended By Shain Thomas', 4, 15);

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  KEY `auth_permission_content_type_id_2f476e4b` (`content_type_id`)
) ENGINE=MyISAM AUTO_INCREMENT=89 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add tbl_login', 7, 'add_tbl_login'),
(26, 'Can change tbl_login', 7, 'change_tbl_login'),
(27, 'Can delete tbl_login', 7, 'delete_tbl_login'),
(28, 'Can view tbl_login', 7, 'view_tbl_login'),
(29, 'Can add tbl_login', 8, 'add_tbl_login'),
(30, 'Can change tbl_login', 8, 'change_tbl_login'),
(31, 'Can delete tbl_login', 8, 'delete_tbl_login'),
(32, 'Can view tbl_login', 8, 'view_tbl_login'),
(33, 'Can add tbl_district', 9, 'add_tbl_district'),
(34, 'Can change tbl_district', 9, 'change_tbl_district'),
(35, 'Can delete tbl_district', 9, 'delete_tbl_district'),
(36, 'Can view tbl_district', 9, 'view_tbl_district'),
(37, 'Can add tbl_department', 10, 'add_tbl_department'),
(38, 'Can change tbl_department', 10, 'change_tbl_department'),
(39, 'Can delete tbl_department', 10, 'delete_tbl_department'),
(40, 'Can view tbl_department', 10, 'view_tbl_department'),
(41, 'Can add tbl_batch', 11, 'add_tbl_batch'),
(42, 'Can change tbl_batch', 11, 'change_tbl_batch'),
(43, 'Can delete tbl_batch', 11, 'delete_tbl_batch'),
(44, 'Can view tbl_batch', 11, 'view_tbl_batch'),
(45, 'Can add tbl_location', 12, 'add_tbl_location'),
(46, 'Can change tbl_location', 12, 'change_tbl_location'),
(47, 'Can delete tbl_location', 12, 'delete_tbl_location'),
(48, 'Can view tbl_location', 12, 'view_tbl_location'),
(49, 'Can add tbl_program', 13, 'add_tbl_program'),
(50, 'Can change tbl_program', 13, 'change_tbl_program'),
(51, 'Can delete tbl_program', 13, 'delete_tbl_program'),
(52, 'Can view tbl_program', 13, 'view_tbl_program'),
(53, 'Can add tbl_student', 14, 'add_tbl_student'),
(54, 'Can change tbl_student', 14, 'change_tbl_student'),
(55, 'Can delete tbl_student', 14, 'delete_tbl_student'),
(56, 'Can view tbl_student', 14, 'view_tbl_student'),
(57, 'Can add training', 15, 'add_training'),
(58, 'Can change training', 15, 'change_training'),
(59, 'Can delete training', 15, 'delete_training'),
(60, 'Can view training', 15, 'view_training'),
(61, 'Can add tbl_training', 15, 'add_tbl_training'),
(62, 'Can change tbl_training', 15, 'change_tbl_training'),
(63, 'Can delete tbl_training', 15, 'delete_tbl_training'),
(64, 'Can view tbl_training', 15, 'view_tbl_training'),
(65, 'Can add tbl_registration', 16, 'add_tbl_registration'),
(66, 'Can change tbl_registration', 16, 'change_tbl_registration'),
(67, 'Can delete tbl_registration', 16, 'delete_tbl_registration'),
(68, 'Can view tbl_registration', 16, 'view_tbl_registration'),
(69, 'Can add tbl_jobpost', 17, 'add_tbl_jobpost'),
(70, 'Can change tbl_jobpost', 17, 'change_tbl_jobpost'),
(71, 'Can delete tbl_jobpost', 17, 'delete_tbl_jobpost'),
(72, 'Can view tbl_jobpost', 17, 'view_tbl_jobpost'),
(73, 'Can add tbl_request', 18, 'add_tbl_request'),
(74, 'Can change tbl_request', 18, 'change_tbl_request'),
(75, 'Can delete tbl_request', 18, 'delete_tbl_request'),
(76, 'Can view tbl_request', 18, 'view_tbl_request'),
(77, 'Can add tbl_scheduledetails', 19, 'add_tbl_scheduledetails'),
(78, 'Can change tbl_scheduledetails', 19, 'change_tbl_scheduledetails'),
(79, 'Can delete tbl_scheduledetails', 19, 'delete_tbl_scheduledetails'),
(80, 'Can view tbl_scheduledetails', 19, 'view_tbl_scheduledetails'),
(81, 'Can add studentschedule', 20, 'add_studentschedule'),
(82, 'Can change studentschedule', 20, 'change_studentschedule'),
(83, 'Can delete studentschedule', 20, 'delete_studentschedule'),
(84, 'Can view studentschedule', 20, 'view_studentschedule'),
(85, 'Can add tbl_studentschedule', 20, 'add_tbl_studentschedule'),
(86, 'Can change tbl_studentschedule', 20, 'change_tbl_studentschedule'),
(87, 'Can delete tbl_studentschedule', 20, 'delete_tbl_studentschedule'),
(88, 'Can view tbl_studentschedule', 20, 'view_tbl_studentschedule');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b` (`user_id`),
  KEY `auth_user_groups_group_id_97559544` (`group_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b` (`user_id`),
  KEY `auth_user_user_permissions_permission_id_1fbb5f2c` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `companyapp_tbl_jobpost`
--

DROP TABLE IF EXISTS `companyapp_tbl_jobpost`;
CREATE TABLE IF NOT EXISTS `companyapp_tbl_jobpost` (
  `jobid` int(11) NOT NULL AUTO_INCREMENT,
  `requirment` varchar(400) NOT NULL,
  `cutoff` int(11) NOT NULL,
  `postdate` date NOT NULL,
  `applicationend` date NOT NULL,
  `remark` varchar(50) NOT NULL,
  `status` varchar(25) NOT NULL,
  `companyid_id` int(11) NOT NULL,
  `photo` varchar(100) NOT NULL,
  PRIMARY KEY (`jobid`),
  KEY `companyapp_tbl_jobpost_companyid_id_20e8c1f1` (`companyid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=27 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `companyapp_tbl_jobpost`
--

INSERT INTO `companyapp_tbl_jobpost` (`jobid`, `requirment`, `cutoff`, `postdate`, `applicationend`, `remark`, `status`, `companyid_id`, `photo`) VALUES
(21, 'required Tester with minimum qualification MCA with 60% mark', 60, '2025-02-21', '2025-03-08', 'Tester', 'Closed', 7, 'santhisoft_RGMNfnp.webp'),
(22, 'Data Analyst requird applied for BCA, MCA, BVOC, MSC Computer Science', 85, '2025-02-25', '2025-03-29', 'Data Analystss', 'Available', 1, 'logos.png'),
(23, 'python developer with minimum 89%cgpa', 89, '2025-03-03', '2025-03-29', 'Python developer', 'Available', 2, 'OIP_G5RZNAi.jpeg'),
(24, 'ASP.net Developer required with 75% CGPA, Good communication skill and Expert in MySQL', 75, '2025-03-04', '2025-03-18', 'ASP.Net Developer', 'Available', 2, 'OIP_czMJJRC.jpeg'),
(25, 'required a faculty experience in JAVA programming', 79, '2025-03-12', '2025-03-29', 'Teacher', 'Available', 2, 'OIP_CHdJt0e.jpeg'),
(26, 'aassd', 85, '2025-03-17', '2025-03-15', 'qwe', 'Closed', 2, 'DALLE_2025-03-07_11.15.12_-_A_modern_professional_logo_for_Job_Sphere._The_design_shoul_bHq0kZz.webp'),
(17, 'Require a Software tester expert in Python 2.74LPA 80% required', 70, '2025-02-06', '2025-03-08', 'PYTHON', 'Closed', 2, 'R_GPKmmyU.png'),
(18, 'require Good Communication Skill in English, Hindi  Require 8 CGPA, Fresher and Experienced Also Applicable', 80, '2025-02-11', '2025-03-08', 'Telephone assistant', 'Closed', 1, 'OIP_1_ptwSpjL.jpeg'),
(19, 'Require a Social Media content creater with Knowledge of Digital Marketing minimum 7 CGPA', 70, '2025-02-12', '2025-03-08', 'Content Creater', 'Closed', 1, 'OIP_1_cHDM4Ei.jpeg');

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6` (`user_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=MyISAM AUTO_INCREMENT=21 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(2, 'auth', 'permission'),
(3, 'auth', 'group'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(6, 'sessions', 'session'),
(7, 'Adminapp', 'tbl_login'),
(8, 'Guestapp', 'tbl_login'),
(9, 'Adminapp', 'tbl_district'),
(10, 'Adminapp', 'tbl_department'),
(11, 'Adminapp', 'tbl_batch'),
(12, 'Adminapp', 'tbl_location'),
(13, 'Adminapp', 'tbl_program'),
(14, 'Adminapp', 'tbl_student'),
(15, 'Adminapp', 'tbl_training'),
(16, 'Guestapp', 'tbl_registration'),
(17, 'companyapp', 'tbl_jobpost'),
(18, 'Adminapp', 'tbl_request'),
(19, 'Adminapp', 'tbl_scheduledetails'),
(20, 'Adminapp', 'tbl_studentschedule');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=44 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(20, 'Guestapp', '0001_initial', '2025-01-07 09:40:40.286807'),
(2, 'contenttypes', '0001_initial', '2025-01-07 09:19:42.424026'),
(3, 'auth', '0001_initial', '2025-01-07 09:19:42.557950'),
(4, 'admin', '0001_initial', '2025-01-07 09:19:42.591285'),
(5, 'admin', '0002_logentry_remove_auto_add', '2025-01-07 09:19:42.598997'),
(6, 'admin', '0003_logentry_add_action_flag_choices', '2025-01-07 09:19:42.605344'),
(7, 'contenttypes', '0002_remove_content_type_name', '2025-01-07 09:19:42.629970'),
(8, 'auth', '0002_alter_permission_name_max_length', '2025-01-07 09:19:42.649053'),
(9, 'auth', '0003_alter_user_email_max_length', '2025-01-07 09:19:42.662769'),
(10, 'auth', '0004_alter_user_username_opts', '2025-01-07 09:19:42.669727'),
(11, 'auth', '0005_alter_user_last_login_null', '2025-01-07 09:19:42.682159'),
(12, 'auth', '0006_require_contenttypes_0002', '2025-01-07 09:19:42.685427'),
(13, 'auth', '0007_alter_validators_add_error_messages', '2025-01-07 09:19:42.692090'),
(14, 'auth', '0008_alter_user_username_max_length', '2025-01-07 09:19:42.704633'),
(15, 'auth', '0009_alter_user_last_name_max_length', '2025-01-07 09:19:42.718419'),
(16, 'auth', '0010_alter_group_name_max_length', '2025-01-07 09:19:42.730589'),
(17, 'auth', '0011_update_proxy_permissions', '2025-01-07 09:19:42.738798'),
(18, 'auth', '0012_alter_user_first_name_max_length', '2025-01-07 09:19:42.751402'),
(19, 'sessions', '0001_initial', '2025-01-07 09:19:42.764605'),
(21, 'Adminapp', '0001_initial', '2025-01-07 10:25:02.089828'),
(22, 'Adminapp', '0002_tbl_department', '2025-01-08 05:32:08.123600'),
(23, 'Adminapp', '0003_tbl_batch', '2025-01-08 06:31:55.505831'),
(24, 'Adminapp', '0004_tbl_location', '2025-01-12 12:20:49.454882'),
(25, 'Adminapp', '0005_tbl_program', '2025-01-13 06:40:58.323159'),
(26, 'Adminapp', '0006_tbl_student', '2025-01-13 10:22:17.519919'),
(27, 'Adminapp', '0007_training', '2025-01-16 09:26:44.294646'),
(28, 'Adminapp', '0008_rename_training_tbl_training', '2025-01-16 10:00:18.552925'),
(29, 'Guestapp', '0002_tbl_registration', '2025-01-17 05:30:14.467707'),
(30, 'companyapp', '0001_initial', '2025-01-23 04:24:12.627715'),
(31, 'companyapp', '0002_alter_tbl_jobpost_requirment', '2025-01-23 08:54:58.666959'),
(32, 'companyapp', '0003_tbl_jobpost_photos', '2025-01-23 09:10:28.805910'),
(33, 'companyapp', '0004_rename_photos_tbl_jobpost_photo', '2025-01-23 09:23:18.622103'),
(34, 'companyapp', '0005_alter_tbl_jobpost_postdate', '2025-01-24 05:36:59.610030'),
(35, 'Adminapp', '0009_tbl_request', '2025-01-28 06:39:36.702582'),
(36, 'Adminapp', '0010_alter_tbl_request_requestdate', '2025-01-28 06:54:07.711519'),
(37, 'Adminapp', '0011_tbl_scheduledetails', '2025-01-30 09:50:06.278572'),
(38, 'Adminapp', '0012_studentschedule', '2025-02-01 05:12:14.379997'),
(39, 'Adminapp', '0013_alter_tbl_student_percentage', '2025-02-01 06:54:56.447299'),
(40, 'companyapp', '0006_alter_tbl_jobpost_cutoff', '2025-02-01 06:55:42.530930'),
(41, 'Adminapp', '0014_rename_studentschedule_tbl_studentschedule', '2025-02-01 08:38:21.858797'),
(42, 'Adminapp', '0015_alter_tbl_studentschedule_scheduleid', '2025-02-11 06:51:38.046094'),
(43, 'Guestapp', '0003_tbl_registration_idproof', '2025-03-10 04:50:36.286379');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('vk9zwcy32olijulb3wxjsatsqhrevh3u', 'eyJsb2dpbmlkIjoxfQ:1tVRHK:NVUu1F6YewiUUF8SMS0xg70KECVv9_ZSbwW_8OLn-14', '2025-01-22 08:19:02.127073'),
('a0gw83ny280nj9nmmaampw4i0h9lv0n0', 'eyJsb2dpbmlkIjoyMX0:1teoP7:kmFuq9NhBBz_SvoS4xE2HuIvQL0g8yPWgwlfhrBIZkA', '2025-02-17 04:49:49.239475'),
('nbelt7etuynht32jsdcfto7w5jd37kc9', 'eyJsb2dpbmlkIjoxMX0:1tvJLf:KMMRE7zkXlFJlNLwbOAvBGNrd2NqSzG9az5DXTFGFDA', '2025-04-03 17:06:27.311485');

-- --------------------------------------------------------

--
-- Table structure for table `guestapp_tbl_login`
--

DROP TABLE IF EXISTS `guestapp_tbl_login`;
CREATE TABLE IF NOT EXISTS `guestapp_tbl_login` (
  `loginid` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(25) NOT NULL,
  `password` varchar(25) NOT NULL,
  `role` varchar(25) NOT NULL,
  `status` varchar(25) NOT NULL,
  PRIMARY KEY (`loginid`)
) ENGINE=MyISAM AUTO_INCREMENT=59 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `guestapp_tbl_login`
--

INSERT INTO `guestapp_tbl_login` (`loginid`, `username`, `password`, `role`, `status`) VALUES
(1, 'admin', 'admin', 'admin', 'confirmed'),
(26, 'Joseph', 'joseph@123', 'student', ''),
(4, 'jerin', 'jerin', 'student', ''),
(5, 'jerin', 'jerin', 'student', ''),
(25, 'sreyakrishna', 'sreya@123', 'student', ''),
(58, 'sivaprasad', 'Sivaprasad234', 'student', ''),
(10, 'tcs', 'tcs123', 'company', 'accepted'),
(11, 'deloit', 'deloit', 'company', 'accepted'),
(22, 'santhisoft', 'santhisoft', 'company', 'accepted'),
(13, 'tcss', 'tcs1234', 'company', 'accepted'),
(24, 'Jerin', 'jerin@123', 'student', ''),
(23, 'sivaprasad', 'n2bL7sfZ', 'student', ''),
(17, 'Rinta', 'Rinta@123', 'student', ''),
(18, 'Nithin', 'Nithin@123', 'student', ''),
(19, 'Rahul', 'Rahul@123', 'student', ''),
(20, 'Jerin', 'Jerin@123', 'student', ''),
(27, 'aishu', '123', 'student', ''),
(28, 'aishu', '123', 'student', ''),
(29, 'jithumon', 'jithumon', 'student', ''),
(30, 'ajay', 'ajay@123', 'student', ''),
(31, 'mahindra', 'mahindra', 'company', 'rejected'),
(32, 'mahindrraa', 'mahin', 'company', 'accepted'),
(33, 'slbs', 'slbs123', 'company', 'accepted'),
(52, 'amzon', 'Amazon123', 'company', 'rejected'),
(35, 'irohub', 'irohub', 'company', 'rejected'),
(36, 'irohub', 'irohub', 'company', 'Not Confirmed'),
(37, 'abcd', 'abcd', 'company', 'Not Confirmed'),
(38, 'abcd', 'abcd', 'company', 'rejected'),
(39, 'jithumon', 'jithu', 'student', ''),
(40, 'jithumon', 'jithu', 'student', ''),
(41, 'ghh', 'bnm', 'student', ''),
(42, 'ghhj', 'njmm', 'student', ''),
(43, 'bnm', 'mnb', 'student', ''),
(44, 'bnm', 'mnb', 'student', ''),
(45, 'bnm', 'mnb', 'student', ''),
(46, 'bnm', 'mnb', 'student', ''),
(47, 'nmb', 'bvc', 'student', ''),
(48, 'hjkmnb', 'mnb', 'student', ''),
(49, 'tyu', 'mnb', 'student', ''),
(50, 'anuja', 'anuja', 'student', ''),
(54, 'Anamika', 'anamika123', 'student', ''),
(53, 'amzon', 'amazon456', 'company', 'accepted'),
(55, 'Anamika', 'anamika456', 'student', ''),
(56, 'meera', 'meera@123', 'student', ''),
(57, 'gourivasudhev', 'gourivasudhev@123', 'student', '');

-- --------------------------------------------------------

--
-- Table structure for table `guestapp_tbl_registration`
--

DROP TABLE IF EXISTS `guestapp_tbl_registration`;
CREATE TABLE IF NOT EXISTS `guestapp_tbl_registration` (
  `companyid` int(11) NOT NULL AUTO_INCREMENT,
  `companyname` varchar(25) NOT NULL,
  `email` varchar(50) NOT NULL,
  `phone` bigint(20) NOT NULL,
  `logo` varchar(100) NOT NULL,
  `description` varchar(500) NOT NULL,
  `locationid_id` int(11) NOT NULL,
  `loginid_id` int(11) NOT NULL,
  `idproof` varchar(100) NOT NULL,
  PRIMARY KEY (`companyid`),
  KEY `Guestapp_tbl_registration_locationid_id_698b5e0b` (`locationid_id`),
  KEY `Guestapp_tbl_registration_loginid_id_f159bbdd` (`loginid_id`)
) ENGINE=MyISAM AUTO_INCREMENT=16 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `guestapp_tbl_registration`
--

INSERT INTO `guestapp_tbl_registration` (`companyid`, `companyname`, `email`, `phone`, `logo`, `description`, `locationid_id`, `loginid_id`, `idproof`) VALUES
(1, 'Deloit', 'deloit56788@gmail.com', 9632587418, 'santhisoft_BUB7TLQ.webp', 'this is an IT company ', 2, 10, '0'),
(2, 'Deloittttt', 'deloit5677@gmail.com', 9632587418, 'R_IAbYheE.png', 'this is an IT company', 2, 11, '0'),
(3, 'TCS', 'tcscarrier@gmail.com', 9654123078, 'R_TFk5gBV.png', 'hrfhguifrref', 8, 13, '0'),
(4, 'abcd', 'nithinlaiju16@gmail.com', 9447547012, 'OIP_cQZV1ml.jpeg', 'eefefefe', 2, 14, '0'),
(5, 'abcd', 'nithinlaiju16@gmail.com', 9447547012, 'OIP_R7wpjz9.jpeg', 'eefefefe', 2, 15, '0'),
(6, 'abcd', 'nithinlaiju16@gmail.com', 9447547012, 'OIP_PPhiGVa.jpeg', 'eefefefe', 7, 16, '0'),
(7, 'Santhisoft Technology', 'santhisofttech@gmail.com', 6932410399, 'santhisoft.webp', 'Santhisoft is a Technology company which is comes under santhigiri college ', 4, 22, '0'),
(8, 'Mahindra Infotech', 'mahindrainfo@gmail.com', 987456321, 'R_swyJRAc.png', 'nothing', 5, 31, '0'),
(9, 'Mahindra Infotech', 'sivaprasadc342@gmail.com', 9874563215, 'R_2AjPFYu.png', 'nothing', 7, 32, '0'),
(10, 'SLBS', 'sivaprasadc342@gmail.com', 987563214, 'wipro-shutterstock-1019x573_JMpbLXp.avif', 'its a busniesss company', 6, 33, '0'),
(11, 'Anuja Technologies', 'sivaprasadc342@gmail.com', 7412369852, 'DALLE_2025-03-07_11.15.12_-_A_modern_professional_logo_for_Job_Sphere._The_design_shoul_DdQAhTk.webp', 'anuja technology is a leading MNC company . our vision is \"AWAKENING TO FUTURE\".', 4, 34, '0'),
(12, 'Irohub infotech', 'sivaprasadc342@gmail.com', 986532744, 'DALLE_2025-03-07_11.15.12_-_A_modern_professional_logo_for_Job_Sphere._The_design_shoul_T1EroME.webp', 'abbsjhjsg', 6, 35, ''),
(13, 'ajdsfjh', 'sivaprasadc342@gmail.com', 985498484, '52e040fc821d75ba65553902ec61d68d_UaZop1j.jpg', 'jgrhjgrhjhr', 5, 38, 'DALLE_2025-03-07_11.15.12_-_A_modern_professional_logo_for_Job_Sphere._The_design_shoul_SroYVg0.webp'),
(14, 'Amazon', 'amazonofficial@gmail.com', 9876543210, 'amazon.jpg', 'Amazon.in: Online Shopping India - Buy Books, Mobile Phones, Laptops, Tablets, Cameras, Toys & Games, Baby Products, Sarees, Salwar suits.', 5, 52, 'business_licence.jpg'),
(15, 'Amazon', 'amazonofficial@gmail.com', 9876543210, 'amazon_moUTNqo.jpg', 'Amazon.in: Online Shopping India - Buy Books, Mobile Phones, Laptops, Tablets, Cameras, Toys & Games, Baby Products, Sarees, Salwar suits.', 5, 53, 'business_licence_w7UVahN.jpg');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
