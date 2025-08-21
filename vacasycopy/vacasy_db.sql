-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 28, 2025 at 07:48 AM
-- Server version: 10.5.0-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `vacasy_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_activities`
--

CREATE TABLE `adminapp_activities` (
  `id` bigint(20) NOT NULL,
  `title` varchar(50) NOT NULL,
  `description` longtext NOT NULL,
  `posted_on` datetime(6) NOT NULL,
  `contact_no` bigint(20) NOT NULL,
  `email` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `adminapp_activities`
--

INSERT INTO `adminapp_activities` (`id`, `title`, `description`, `posted_on`, `contact_no`, `email`) VALUES
(5, 'Summer BeatZzz', 'Get ready to unleash your inner superstar at the \"Summer Beats: Kids\' Song Showdown,\" a thrilling song competition designed just for kids during the sunny, fun-filled days of summer! Hosted by Vacasy Vibe, this event invites young singers aged 5-12 to showcase their vocal talents, creativity, and passion for music.', '2025-05-24 00:00:00.000000', 7736461296, 'vacasy@gmail.com'),
(6, 'Voices of Tomorrow', '\"Voices of Tomorrow: Kids Speak Out!\" is an exciting speaking competition designed to empower young minds and celebrate their ability to express ideas with confidence and creativity. Tailored for children aged 6-12, this event provides a vibrant platform where kids can share their thoughts on topics ranging from dreams and adventures to the world they envision for the future.', '2025-06-13 00:00:00.000000', 9446664574, 'Talenthunt@gmail.com'),
(7, 'Doodle Mania : Unleash Your Inner Artist!', 'Get ready for Doodle Mania: Unleash Your Inner Artist!—the ultimate drawing showdown for kids aged 5-12, brought to you by Vacasy Vibe! This electrifying competition is all about letting young imaginations run wild, turning blank pages into explosions of color, quirky characters, and crazy cool ideas.', '2025-04-01 00:00:00.000000', 7558086546, 'kidsart@gmail.com');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_category`
--

CREATE TABLE `adminapp_category` (
  `id` bigint(20) NOT NULL,
  `category_name` varchar(50) NOT NULL,
  `category_image` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `adminapp_category`
--

INSERT INTO `adminapp_category` (`id`, `category_name`, `category_image`) VALUES
(1, 'Colour Management', 'category_images/s1.png'),
(2, 'Language & Speaking', 'category_images/s2.png'),
(3, 'General Knowledge', 'category_images/s3.png');

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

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
(25, 'Can add login', 7, 'add_login'),
(26, 'Can change login', 7, 'change_login'),
(27, 'Can delete login', 7, 'delete_login'),
(28, 'Can view login', 7, 'view_login'),
(29, 'Can add teacher', 8, 'add_teacher'),
(30, 'Can change teacher', 8, 'change_teacher'),
(31, 'Can delete teacher', 8, 'delete_teacher'),
(32, 'Can view teacher', 8, 'view_teacher'),
(33, 'Can add district', 9, 'add_district'),
(34, 'Can change district', 9, 'change_district'),
(35, 'Can delete district', 9, 'delete_district'),
(36, 'Can view district', 9, 'view_district'),
(37, 'Can add parent', 10, 'add_parent'),
(38, 'Can change parent', 10, 'change_parent'),
(39, 'Can delete parent', 10, 'delete_parent'),
(40, 'Can view parent', 10, 'view_parent'),
(41, 'Can add category', 11, 'add_category'),
(42, 'Can change category', 11, 'change_category'),
(43, 'Can delete category', 11, 'delete_category'),
(44, 'Can view category', 11, 'view_category'),
(45, 'Can add activities', 12, 'add_activities'),
(46, 'Can change activities', 12, 'change_activities'),
(47, 'Can delete activities', 12, 'delete_activities'),
(48, 'Can view activities', 12, 'view_activities'),
(49, 'Can add classes', 13, 'add_classes'),
(50, 'Can change classes', 13, 'change_classes'),
(51, 'Can delete classes', 13, 'delete_classes'),
(52, 'Can view classes', 13, 'view_classes'),
(53, 'Can add days', 14, 'add_days'),
(54, 'Can change days', 14, 'change_days'),
(55, 'Can delete days', 14, 'delete_days'),
(56, 'Can view days', 14, 'view_days'),
(57, 'Can add batch', 15, 'add_batch'),
(58, 'Can change batch', 15, 'change_batch'),
(59, 'Can delete batch', 15, 'delete_batch'),
(60, 'Can view batch', 15, 'view_batch'),
(61, 'Can add batchschedule', 16, 'add_batchschedule'),
(62, 'Can change batchschedule', 16, 'change_batchschedule'),
(63, 'Can delete batchschedule', 16, 'delete_batchschedule'),
(64, 'Can view batchschedule', 16, 'view_batchschedule'),
(65, 'Can add child', 17, 'add_child'),
(66, 'Can change child', 17, 'change_child'),
(67, 'Can delete child', 17, 'delete_child'),
(68, 'Can view child', 17, 'view_child'),
(69, 'Can add teacher location', 18, 'add_teacherlocation'),
(70, 'Can change teacher location', 18, 'change_teacherlocation'),
(71, 'Can delete teacher location', 18, 'delete_teacherlocation'),
(72, 'Can view teacher location', 18, 'view_teacherlocation'),
(73, 'Can add teacher fee', 19, 'add_teacherfee'),
(74, 'Can change teacher fee', 19, 'change_teacherfee'),
(75, 'Can delete teacher fee', 19, 'delete_teacherfee'),
(76, 'Can view teacher fee', 19, 'view_teacherfee'),
(77, 'Can add entrolment', 20, 'add_entrolment'),
(78, 'Can change entrolment', 20, 'change_entrolment'),
(79, 'Can delete entrolment', 20, 'delete_entrolment'),
(80, 'Can view entrolment', 20, 'view_entrolment'),
(81, 'Can add adminpayment', 21, 'add_adminpayment'),
(82, 'Can change adminpayment', 21, 'change_adminpayment'),
(83, 'Can delete adminpayment', 21, 'delete_adminpayment'),
(84, 'Can view adminpayment', 21, 'view_adminpayment'),
(85, 'Can add progress', 22, 'add_progress'),
(86, 'Can change progress', 22, 'change_progress'),
(87, 'Can delete progress', 22, 'delete_progress'),
(88, 'Can view progress', 22, 'view_progress'),
(89, 'Can add payment', 23, 'add_payment'),
(90, 'Can change payment', 23, 'change_payment'),
(91, 'Can delete payment', 23, 'delete_payment'),
(92, 'Can view payment', 23, 'view_payment'),
(93, 'Can add childlogin', 24, 'add_childlogin'),
(94, 'Can change childlogin', 24, 'change_childlogin'),
(95, 'Can delete childlogin', 24, 'delete_childlogin'),
(96, 'Can view childlogin', 24, 'view_childlogin'),
(97, 'Can add shedule', 25, 'add_shedule'),
(98, 'Can change shedule', 25, 'change_shedule'),
(99, 'Can delete shedule', 25, 'delete_shedule'),
(100, 'Can view shedule', 25, 'view_shedule'),
(101, 'Can add teacher review', 26, 'add_teacherreview'),
(102, 'Can change teacher review', 26, 'change_teacherreview'),
(103, 'Can delete teacher review', 26, 'delete_teacherreview'),
(104, 'Can view teacher review', 26, 'view_teacherreview');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(12, 'adminapp', 'activities'),
(11, 'adminapp', 'category'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(9, 'homeapp', 'district'),
(7, 'homeapp', 'login'),
(10, 'homeapp', 'parent'),
(8, 'homeapp', 'teacher'),
(21, 'parentapp', 'adminpayment'),
(17, 'parentapp', 'child'),
(24, 'parentapp', 'childlogin'),
(20, 'parentapp', 'entrolment'),
(23, 'parentapp', 'payment'),
(26, 'parentapp', 'teacherreview'),
(6, 'sessions', 'session'),
(15, 'teacherapp', 'batch'),
(16, 'teacherapp', 'batchschedule'),
(13, 'teacherapp', 'classes'),
(14, 'teacherapp', 'days'),
(22, 'teacherapp', 'progress'),
(25, 'teacherapp', 'shedule'),
(19, 'teacherapp', 'teacherfee'),
(18, 'teacherapp', 'teacherlocation');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-02-06 08:20:25.000000'),
(2, 'auth', '0001_initial', '2025-02-06 08:20:26.000000'),
(3, 'admin', '0001_initial', '2025-02-06 08:20:26.000000'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-02-06 08:20:26.000000'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-02-06 08:20:26.000000'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-02-06 08:20:26.000000'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-02-06 08:20:26.000000'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-02-06 08:20:26.000000'),
(9, 'auth', '0004_alter_user_username_opts', '2025-02-06 08:20:26.000000'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-02-06 08:20:26.000000'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-02-06 08:20:26.000000'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-02-06 08:20:26.000000'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-02-06 08:20:26.000000'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-02-06 08:20:26.000000'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-02-06 08:20:26.000000'),
(16, 'auth', '0011_update_proxy_permissions', '2025-02-06 08:20:26.000000'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-02-06 08:20:26.000000'),
(18, 'homeapp', '0001_initial', '2025-02-06 08:20:26.000000'),
(19, 'sessions', '0001_initial', '2025-02-06 08:20:26.000000'),
(20, 'homeapp', '0002_district_alter_teacher_name_parent', '2025-02-09 07:47:02.000000'),
(21, 'adminapp', '0001_initial', '2025-02-09 08:11:29.000000'),
(22, 'adminapp', '0002_activities', '2025-02-09 09:25:13.000000'),
(23, 'adminapp', '0003_alter_activities_description', '2025-02-10 06:03:05.000000'),
(24, 'homeapp', '0003_teacher_status', '2025-02-10 06:03:05.000000'),
(25, 'teacherapp', '0001_initial', '2025-02-10 09:07:06.000000'),
(26, 'homeapp', '0004_teacher_category', '2025-02-10 09:17:10.000000'),
(27, 'homeapp', '0005_teacher_certificate', '2025-02-10 09:30:02.000000'),
(28, 'teacherapp', '0002_days_delete_classes', '2025-02-10 09:49:56.000000'),
(29, 'teacherapp', '0003_batch', '2025-02-10 09:51:59.000000'),
(30, 'teacherapp', '0004_remove_batch_day_remove_batch_timefrom_and_more', '2025-02-10 09:57:36.000000'),
(31, 'parentapp', '0001_initial', '2025-02-25 18:24:49.248962'),
(32, 'teacherapp', '0005_teacherfee_teacherlocation', '2025-02-25 19:59:41.915060'),
(33, 'teacherapp', '0006_alter_teacherfee_fee', '2025-02-26 05:22:08.349375'),
(34, 'teacherapp', '0007_alter_teacherlocation_latitude_and_more', '2025-02-26 05:23:43.378654'),
(35, 'parentapp', '0002_entrolment', '2025-02-26 15:38:14.996387'),
(36, 'parentapp', '0003_adminpayment', '2025-03-11 09:45:33.041443'),
(37, 'teacherapp', '0008_progress', '2025-03-14 06:00:18.383701'),
(38, 'parentapp', '0004_payment', '2025-03-14 17:42:34.896721'),
(39, 'parentapp', '0005_childlogin', '2025-03-15 06:22:31.474343'),
(40, 'teacherapp', '0009_shedule', '2025-03-15 10:59:29.541476'),
(41, 'teacherapp', '0010_remove_shedule_time', '2025-03-17 08:59:15.841154'),
(42, 'teacherapp', '0011_alter_shedule_bachshedule', '2025-03-20 18:37:42.285015'),
(43, 'teacherapp', '0012_alter_shedule_bachshedule', '2025-03-21 18:01:46.675622'),
(44, 'teacherapp', '0013_rename_bachshedule_shedule_batch', '2025-03-21 18:08:00.290779'),
(45, 'parentapp', '0006_teacherreview', '2025-03-28 05:24:05.168196');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('14tyzszdn9fbrbsnre7wd0ggyysyycmx', 'eyJ1c2VyX2lkIjoxLCJzZWxlY3RlZGNhdGVnb3J5IjozfQ:1trwAV:4YkFqeSz0QsnJ9PRX2xT6NlW63X2uRtE2uILC-2kbC8', '2025-03-25 09:44:59.448904'),
('5kh4xg38klz8bqp8be1w19p0tpwdz8cq', 'eyJ1c2VyX2lkIjo0LCJzZWxlY3RlZGNhdGVnb3J5IjozfQ:1tuRc2:ReQ2AF6oILRULRLA6dKI1p_vn5R3rahtOy2bKBVGxGE', '2025-04-01 07:43:46.075296'),
('9yfjln01pn6ikmewg4bv6sscfxjl26v4', 'eyJ1c2VyX2lkIjoxMCwic2VsZWN0ZWRjYXRlZ29yeSI6Mn0:1twOZb:h7YR2_-AD4D5G_XgqqTRXDgbxN7OQaRLOaKHzWS24nk', '2025-04-06 16:53:19.719156'),
('gguc5nfwwobt5hfsu7b5yjlx30cb1qzk', 'eyJ1c2VyX2lkIjoxLCJzZWxlY3RlZGNhdGVnb3J5IjozfQ:1tqyp7:HXZHu9MrwCWtS3JThc5sZIRNRmUcAgBLI-X0bYaXJGk', '2025-03-22 18:22:57.675297'),
('rg8baea5d6fsi4laodllezewstk5e3z8', 'eyJ1c2VyX2lkIjo0LCJzZWxlY3RlZGNhdGVnb3J5IjozfQ:1tnaEC:DDmfMOaNkNw4k3zlV1RM-MEtHEWvt1k55z8yQk3zWng', '2025-03-13 09:30:48.057069'),
('u3zvargghwn6zknfgake280xyertn4pn', 'eyJ1c2VyX2lkIjoyfQ:1tmBaL:l4RzTmbPTgz2JjdRmm7zdVQUu1kly4ll6CvhYYBA7ms', '2025-03-09 12:59:53.000000'),
('vvqdzlm0o43ac2ngufcf97h8m5qg9vuu', 'eyJ1c2VyX2lkIjo5fQ:1tvUiB:nx4W2QwKcBJbxRq8aBPUf4GriERjSbgFa_v0Hcp9g0c', '2025-04-04 05:14:27.208469');

-- --------------------------------------------------------

--
-- Table structure for table `homeapp_district`
--

CREATE TABLE `homeapp_district` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `homeapp_district`
--

INSERT INTO `homeapp_district` (`id`, `name`) VALUES
(1, 'Trivandrum'),
(2, 'kollam');

-- --------------------------------------------------------

--
-- Table structure for table `homeapp_login`
--

CREATE TABLE `homeapp_login` (
  `id` bigint(20) NOT NULL,
  `email` varchar(50) NOT NULL,
  `password` varchar(100) NOT NULL,
  `usertype` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `homeapp_login`
--

INSERT INTO `homeapp_login` (`id`, `email`, `password`, `usertype`) VALUES
(2, 'parent1@gmail.com', 'parent123', 'parent'),
(3, '2@gmail.com', 'qwerty', 'parent'),
(4, 'admin@gmail.com', 'admin123', 'admin'),
(8, 'aa@gmail.com', 'qwerty', 'parent'),
(12, 'childone@gmail.com', 'child123', 'student'),
(13, 'child2@gmail.com', 'child123', 'student'),
(14, 'sen@gmail.com', 'qwerty', 'student'),
(16, 'athul@gmail.com', 'qwerty', 'teacher'),
(17, 'johns@gmail.com', 'qwerty', 'teacher'),
(18, 'arya@gmail.com', 'qwerty', 'teacher'),
(19, 'ramesh@gmail.com', 'qwerty', 'parent'),
(20, 'sachin@gmail.com', 'qwerty', 'student'),
(21, 'george@gmail.com', 'qwerty', 'parent'),
(22, 'zen@gmail.com', 'qwerty', 'student'),
(23, 'tendulkar@gmail.com', 'qwerty', 'student');

-- --------------------------------------------------------

--
-- Table structure for table `homeapp_parent`
--

CREATE TABLE `homeapp_parent` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `phone_number` bigint(20) NOT NULL,
  `occupation` varchar(100) NOT NULL,
  `city` varchar(100) NOT NULL,
  `district_id_id` bigint(20) NOT NULL,
  `login_id_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `homeapp_parent`
--

INSERT INTO `homeapp_parent` (`id`, `name`, `phone_number`, `occupation`, `city`, `district_id_id`, `login_id_id`) VALUES
(1, 'parent', 1234567890, 'business', 'p1@gmail.com', 1, 2),
(2, 'parenttwo', 987654321, 'Dd', 'shornur', 2, 3),
(3, 'aa', 1234567890, 'za', 'kk', 1, 8),
(4, 'Ramesh', 7778899007, 'Business', 'venyaramoodu', 1, 19),
(5, 'George', 2345678765, 'Business Analyst', 'varkala', 2, 21);

-- --------------------------------------------------------

--
-- Table structure for table `homeapp_teacher`
--

CREATE TABLE `homeapp_teacher` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `phone_number` bigint(20) NOT NULL,
  `qualification` varchar(100) NOT NULL,
  `description` varchar(300) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `login_id_id` bigint(20) NOT NULL,
  `status` varchar(30) NOT NULL,
  `category_id` bigint(20) NOT NULL,
  `certificate` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `homeapp_teacher`
--

INSERT INTO `homeapp_teacher` (`id`, `name`, `phone_number`, `qualification`, `description`, `photo`, `login_id_id`, `status`, `category_id`, `certificate`) VALUES
(9, 'Athul', 7736461296, 'MA Literature', 'Working actively in this field for five years.', 'teacher_image/DSC_0384_XpoJ367.JPG', 16, 'approve', 2, 'certificate/453120_JfCaAXs.jpg'),
(10, 'Johns', 7736461296, 'MCA', 'Literally working for two years and teach all over 1000+ students over four countries.', 'teacher_image/DSC_0072_spW2BGH.JPG', 17, 'approve', 1, 'certificate/453120_TGfbESo.jpg'),
(11, 'Arya', 1223324565, 'MCA', 'arya@gmail.com', 'teacher_image/DSC_0095.JPG', 18, 'pending', 3, 'certificate/453120_bWBjwLD.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `parentapp_adminpayment`
--

CREATE TABLE `parentapp_adminpayment` (
  `id` bigint(20) NOT NULL,
  `date` date NOT NULL,
  `entrolment_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `parentapp_adminpayment`
--

INSERT INTO `parentapp_adminpayment` (`id`, `date`, `entrolment_id`) VALUES
(4, '2025-03-19', 12),
(5, '2025-03-19', 13),
(6, '2025-03-19', 14),
(7, '2025-03-19', 15),
(8, '2025-03-20', 16),
(9, '2025-03-22', 17);

-- --------------------------------------------------------

--
-- Table structure for table `parentapp_child`
--

CREATE TABLE `parentapp_child` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `dob` date NOT NULL,
  `photo` varchar(100) NOT NULL,
  `gender` varchar(10) NOT NULL,
  `hobbies` longtext DEFAULT NULL,
  `parent_id_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `parentapp_child`
--

INSERT INTO `parentapp_child` (`id`, `name`, `dob`, `photo`, `gender`, `hobbies`, `parent_id_id`) VALUES
(1, 'childone', '2000-06-07', 'child_image/IMG_9271.JPG', 'Female', 'dgdsdgfhgsdh gghf', 1),
(4, 'yellow', '2015-10-31', 'child_image/faa3951a-ecc0-4b13-a694-c1c258d27d78_LmoKaUs.jpg', 'Male', 'dfdfgjkl;\'\' sdfghj,.', 1),
(6, 'sachin', '2021-04-01', 'child_image/Screenshot_2025-03-19_105855.png', 'Male', 'Pess , Football, Reading', 4),
(7, 'Tendulkar', '2020-07-08', 'child_image/Screenshot_2025-03-19_105910.png', 'Male', 'Reading, Playing', 4),
(8, 'sen', '2022-02-01', 'child_image/Screenshot_2025-03-19_105935.png', 'Male', 'singing', 5);

-- --------------------------------------------------------

--
-- Table structure for table `parentapp_childlogin`
--

CREATE TABLE `parentapp_childlogin` (
  `id` bigint(20) NOT NULL,
  `child_id` bigint(20) NOT NULL,
  `login_id_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `parentapp_childlogin`
--

INSERT INTO `parentapp_childlogin` (`id`, `child_id`, `login_id_id`) VALUES
(1, 1, 12),
(2, 4, 13),
(4, 6, 20),
(5, 8, 22),
(6, 7, 23);

-- --------------------------------------------------------

--
-- Table structure for table `parentapp_entrolment`
--

CREATE TABLE `parentapp_entrolment` (
  `id` bigint(20) NOT NULL,
  `joiningdate` date NOT NULL,
  `status` varchar(100) NOT NULL,
  `batch_id_id` bigint(20) NOT NULL,
  `category_id` bigint(20) NOT NULL,
  `child_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `parentapp_entrolment`
--

INSERT INTO `parentapp_entrolment` (`id`, `joiningdate`, `status`, `batch_id_id`, `category_id`, `child_id`) VALUES
(12, '2025-03-19', 'active', 14, 1, 6),
(13, '2025-03-19', 'active', 12, 2, 7),
(14, '2025-03-19', 'active', 13, 2, 8),
(15, '2025-03-19', 'active', 14, 1, 8),
(16, '2025-03-20', 'active', 14, 1, 1),
(17, '2025-03-22', 'active', 12, 2, 6);

-- --------------------------------------------------------

--
-- Table structure for table `parentapp_payment`
--

CREATE TABLE `parentapp_payment` (
  `id` bigint(20) NOT NULL,
  `date` date NOT NULL,
  `amount` int(11) NOT NULL,
  `entrolment_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `parentapp_payment`
--

INSERT INTO `parentapp_payment` (`id`, `date`, `amount`, `entrolment_id`) VALUES
(3, '2025-03-19', 1000, 13),
(4, '2025-03-19', 1000, 14),
(5, '2025-03-22', 800, 12);

-- --------------------------------------------------------

--
-- Table structure for table `parentapp_teacherreview`
--

CREATE TABLE `parentapp_teacherreview` (
  `id` bigint(20) NOT NULL,
  `rating` smallint(5) UNSIGNED NOT NULL CHECK (`rating` >= 0),
  `review` longtext DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `child_id` bigint(20) NOT NULL,
  `parent_id` bigint(20) NOT NULL,
  `teacher_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `parentapp_teacherreview`
--

INSERT INTO `parentapp_teacherreview` (`id`, `rating`, `review`, `created_at`, `child_id`, `parent_id`, `teacher_id`) VALUES
(1, 2, 'xxgfggh', '2025-03-28 05:54:54.099230', 1, 1, 10);

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_batch`
--

CREATE TABLE `teacherapp_batch` (
  `id` bigint(20) NOT NULL,
  `teacher_id` bigint(20) NOT NULL,
  `batchname` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_batch`
--

INSERT INTO `teacherapp_batch` (`id`, `teacher_id`, `batchname`) VALUES
(12, 9, 'weekend batch'),
(13, 9, 'Regular batch'),
(14, 10, 'Boys'),
(15, 10, 'Girls');

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_batchschedule`
--

CREATE TABLE `teacherapp_batchschedule` (
  `id` bigint(20) NOT NULL,
  `timefrom` time(6) NOT NULL,
  `timeto` time(6) NOT NULL,
  `batch_id` bigint(20) NOT NULL,
  `day_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_batchschedule`
--

INSERT INTO `teacherapp_batchschedule` (`id`, `timefrom`, `timeto`, `batch_id`, `day_id`) VALUES
(24, '11:00:00.000000', '12:30:00.000000', 12, 1),
(25, '10:00:00.000000', '12:30:00.000000', 12, 2),
(26, '10:30:00.000000', '11:30:00.000000', 13, 2),
(27, '10:30:00.000000', '11:30:00.000000', 13, 3),
(28, '10:30:00.000000', '11:30:00.000000', 13, 4),
(29, '09:30:00.000000', '10:30:00.000000', 13, 6),
(30, '09:30:00.000000', '10:30:00.000000', 13, 5),
(31, '11:00:00.000000', '12:00:00.000000', 14, 2),
(32, '11:00:00.000000', '12:00:00.000000', 14, 4),
(33, '11:00:00.000000', '12:00:00.000000', 14, 6),
(34, '09:00:00.000000', '10:00:00.000000', 15, 2),
(35, '09:00:00.000000', '10:00:00.000000', 15, 4),
(36, '09:00:00.000000', '10:00:00.000000', 15, 6),
(37, '03:30:00.000000', '04:30:00.000000', 12, 3);

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_days`
--

CREATE TABLE `teacherapp_days` (
  `id` bigint(20) NOT NULL,
  `dayname` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_days`
--

INSERT INTO `teacherapp_days` (`id`, `dayname`) VALUES
(1, 'Sunday'),
(2, 'Monday'),
(3, 'Tuesday'),
(4, 'Wednesday'),
(5, 'Thursday'),
(6, 'Friday'),
(7, 'Saturday');

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_progress`
--

CREATE TABLE `teacherapp_progress` (
  `id` bigint(20) NOT NULL,
  `date` date NOT NULL,
  `details` varchar(500) NOT NULL,
  `score` int(11) NOT NULL,
  `batch_id` bigint(20) NOT NULL,
  `child_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_progress`
--

INSERT INTO `teacherapp_progress` (`id`, `date`, `details`, `score`, `batch_id`, `child_id`) VALUES
(8, '2025-03-22', 'Good performance', 22, 12, 7),
(9, '2025-03-28', 'It’s a joy to see their confidence grow as they explore new techniques and express their unique ideas.', 24, 12, 7);

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_shedule`
--

CREATE TABLE `teacherapp_shedule` (
  `id` bigint(20) NOT NULL,
  `links` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `batch_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_shedule`
--

INSERT INTO `teacherapp_shedule` (`id`, `links`, `date`, `batch_id`) VALUES
(9, 'sdfg', '2025-03-22', 13),
(11, 'saddfghjkl', '2025-03-23', 12),
(12, 'saddfghjkl', '2025-03-24', 14),
(13, 'xcvbnm', '2025-03-26', 14),
(14, 'fcgvhbjn', '2025-03-21', 14),
(19, ' https://meet.google.com/abc-xyz', '2025-03-30', 12),
(20, 'https://meet.google.com/fvg-ert', '2025-03-31', 12),
(21, 'https://meet.google.com/qaz-edc', '2025-03-28', 13);

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_teacherfee`
--

CREATE TABLE `teacherapp_teacherfee` (
  `id` bigint(20) NOT NULL,
  `fee` decimal(10,2) NOT NULL,
  `teacher_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_teacherfee`
--

INSERT INTO `teacherapp_teacherfee` (`id`, `fee`, `teacher_id`) VALUES
(4, 800.00, 10),
(5, 1000.00, 9);

-- --------------------------------------------------------

--
-- Table structure for table `teacherapp_teacherlocation`
--

CREATE TABLE `teacherapp_teacherlocation` (
  `id` bigint(20) NOT NULL,
  `latitude` decimal(9,6) NOT NULL,
  `longitude` decimal(9,6) NOT NULL,
  `teacher_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `teacherapp_teacherlocation`
--

INSERT INTO `teacherapp_teacherlocation` (`id`, `latitude`, `longitude`, `teacher_id`) VALUES
(4, 9.931233, 76.267304, 10),
(5, 9.931233, 76.267304, 9);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `adminapp_activities`
--
ALTER TABLE `adminapp_activities`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `adminapp_category`
--
ALTER TABLE `adminapp_category`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `homeapp_district`
--
ALTER TABLE `homeapp_district`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `homeapp_login`
--
ALTER TABLE `homeapp_login`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `homeapp_parent`
--
ALTER TABLE `homeapp_parent`
  ADD PRIMARY KEY (`id`),
  ADD KEY `homeapp_parent_district_id_id_b5d360ba_fk_homeapp_district_id` (`district_id_id`),
  ADD KEY `homeapp_parent_login_id_id_63b2f0d5_fk_homeapp_login_id` (`login_id_id`);

--
-- Indexes for table `homeapp_teacher`
--
ALTER TABLE `homeapp_teacher`
  ADD PRIMARY KEY (`id`),
  ADD KEY `homeapp_teacher_login_id_id_74acf742_fk_homeapp_login_id` (`login_id_id`),
  ADD KEY `homeapp_teacher_category_id_c26dbe77_fk_adminapp_category_id` (`category_id`);

--
-- Indexes for table `parentapp_adminpayment`
--
ALTER TABLE `parentapp_adminpayment`
  ADD PRIMARY KEY (`id`),
  ADD KEY `parentapp_adminpayme_entrolment_id_61d2e78e_fk_parentapp` (`entrolment_id`);

--
-- Indexes for table `parentapp_child`
--
ALTER TABLE `parentapp_child`
  ADD PRIMARY KEY (`id`),
  ADD KEY `parentapp_child_parent_id_id_5534c556_fk_homeapp_parent_id` (`parent_id_id`);

--
-- Indexes for table `parentapp_childlogin`
--
ALTER TABLE `parentapp_childlogin`
  ADD PRIMARY KEY (`id`),
  ADD KEY `parentapp_childlogin_child_id_c8682da7_fk_parentapp_child_id` (`child_id`),
  ADD KEY `parentapp_childlogin_login_id_id_301d982c_fk_homeapp_login_id` (`login_id_id`);

--
-- Indexes for table `parentapp_entrolment`
--
ALTER TABLE `parentapp_entrolment`
  ADD PRIMARY KEY (`id`),
  ADD KEY `parentapp_entrolment_batch_id_id_53f42eaf_fk_teacherapp_batch_id` (`batch_id_id`),
  ADD KEY `parentapp_entrolment_category_id_6dffff21_fk_adminapp_` (`category_id`),
  ADD KEY `parentapp_entrolment_child_id_faf3c3ee_fk_parentapp_child_id` (`child_id`);

--
-- Indexes for table `parentapp_payment`
--
ALTER TABLE `parentapp_payment`
  ADD PRIMARY KEY (`id`),
  ADD KEY `parentapp_payment_entrolment_id_7922e3ba_fk_parentapp` (`entrolment_id`);

--
-- Indexes for table `parentapp_teacherreview`
--
ALTER TABLE `parentapp_teacherreview`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `parentapp_teacherreview_teacher_id_parent_id_chi_4e97a9e7_uniq` (`teacher_id`,`parent_id`,`child_id`),
  ADD KEY `parentapp_teacherreview_child_id_3bfa2bbc_fk_parentapp_child_id` (`child_id`),
  ADD KEY `parentapp_teacherreview_parent_id_250b0176_fk_homeapp_parent_id` (`parent_id`);

--
-- Indexes for table `teacherapp_batch`
--
ALTER TABLE `teacherapp_batch`
  ADD PRIMARY KEY (`id`),
  ADD KEY `teacherapp_batch_teacher_id_d0e6b87f_fk_homeapp_teacher_id` (`teacher_id`);

--
-- Indexes for table `teacherapp_batchschedule`
--
ALTER TABLE `teacherapp_batchschedule`
  ADD PRIMARY KEY (`id`),
  ADD KEY `teacherapp_batchsche_batch_id_e8eb3925_fk_teacherap` (`batch_id`),
  ADD KEY `teacherapp_batchschedule_day_id_70a54d41_fk_teacherapp_days_id` (`day_id`);

--
-- Indexes for table `teacherapp_days`
--
ALTER TABLE `teacherapp_days`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `teacherapp_progress`
--
ALTER TABLE `teacherapp_progress`
  ADD PRIMARY KEY (`id`),
  ADD KEY `teacherapp_progress_batch_id_44ad6710_fk_teacherapp_batch_id` (`batch_id`),
  ADD KEY `teacherapp_progress_child_id_7233ad8c_fk_parentapp_child_id` (`child_id`);

--
-- Indexes for table `teacherapp_shedule`
--
ALTER TABLE `teacherapp_shedule`
  ADD PRIMARY KEY (`id`),
  ADD KEY `teacherapp_shedule_bachshedule_id_e4aa9968_fk_teacherap` (`batch_id`);

--
-- Indexes for table `teacherapp_teacherfee`
--
ALTER TABLE `teacherapp_teacherfee`
  ADD PRIMARY KEY (`id`),
  ADD KEY `teacherapp_teacherfee_teacher_id_88d8a879_fk_homeapp_teacher_id` (`teacher_id`);

--
-- Indexes for table `teacherapp_teacherlocation`
--
ALTER TABLE `teacherapp_teacherlocation`
  ADD PRIMARY KEY (`id`),
  ADD KEY `teacherapp_teacherlo_teacher_id_fbcfce4a_fk_homeapp_t` (`teacher_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `adminapp_activities`
--
ALTER TABLE `adminapp_activities`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `adminapp_category`
--
ALTER TABLE `adminapp_category`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=105;

--
-- AUTO_INCREMENT for table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=46;

--
-- AUTO_INCREMENT for table `homeapp_district`
--
ALTER TABLE `homeapp_district`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `homeapp_login`
--
ALTER TABLE `homeapp_login`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=24;

--
-- AUTO_INCREMENT for table `homeapp_parent`
--
ALTER TABLE `homeapp_parent`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `homeapp_teacher`
--
ALTER TABLE `homeapp_teacher`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `parentapp_adminpayment`
--
ALTER TABLE `parentapp_adminpayment`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `parentapp_child`
--
ALTER TABLE `parentapp_child`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `parentapp_childlogin`
--
ALTER TABLE `parentapp_childlogin`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `parentapp_entrolment`
--
ALTER TABLE `parentapp_entrolment`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `parentapp_payment`
--
ALTER TABLE `parentapp_payment`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `parentapp_teacherreview`
--
ALTER TABLE `parentapp_teacherreview`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `teacherapp_batch`
--
ALTER TABLE `teacherapp_batch`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `teacherapp_batchschedule`
--
ALTER TABLE `teacherapp_batchschedule`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=38;

--
-- AUTO_INCREMENT for table `teacherapp_days`
--
ALTER TABLE `teacherapp_days`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `teacherapp_progress`
--
ALTER TABLE `teacherapp_progress`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `teacherapp_shedule`
--
ALTER TABLE `teacherapp_shedule`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT for table `teacherapp_teacherfee`
--
ALTER TABLE `teacherapp_teacherfee`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `teacherapp_teacherlocation`
--
ALTER TABLE `teacherapp_teacherlocation`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `homeapp_parent`
--
ALTER TABLE `homeapp_parent`
  ADD CONSTRAINT `homeapp_parent_district_id_id_b5d360ba_fk_homeapp_district_id` FOREIGN KEY (`district_id_id`) REFERENCES `homeapp_district` (`id`),
  ADD CONSTRAINT `homeapp_parent_login_id_id_63b2f0d5_fk_homeapp_login_id` FOREIGN KEY (`login_id_id`) REFERENCES `homeapp_login` (`id`);

--
-- Constraints for table `homeapp_teacher`
--
ALTER TABLE `homeapp_teacher`
  ADD CONSTRAINT `homeapp_teacher_category_id_c26dbe77_fk_adminapp_category_id` FOREIGN KEY (`category_id`) REFERENCES `adminapp_category` (`id`),
  ADD CONSTRAINT `homeapp_teacher_login_id_id_74acf742_fk_homeapp_login_id` FOREIGN KEY (`login_id_id`) REFERENCES `homeapp_login` (`id`);

--
-- Constraints for table `parentapp_adminpayment`
--
ALTER TABLE `parentapp_adminpayment`
  ADD CONSTRAINT `parentapp_adminpayme_entrolment_id_61d2e78e_fk_parentapp` FOREIGN KEY (`entrolment_id`) REFERENCES `parentapp_entrolment` (`id`);

--
-- Constraints for table `parentapp_child`
--
ALTER TABLE `parentapp_child`
  ADD CONSTRAINT `parentapp_child_parent_id_id_5534c556_fk_homeapp_parent_id` FOREIGN KEY (`parent_id_id`) REFERENCES `homeapp_parent` (`id`);

--
-- Constraints for table `parentapp_childlogin`
--
ALTER TABLE `parentapp_childlogin`
  ADD CONSTRAINT `parentapp_childlogin_child_id_c8682da7_fk_parentapp_child_id` FOREIGN KEY (`child_id`) REFERENCES `parentapp_child` (`id`),
  ADD CONSTRAINT `parentapp_childlogin_login_id_id_301d982c_fk_homeapp_login_id` FOREIGN KEY (`login_id_id`) REFERENCES `homeapp_login` (`id`);

--
-- Constraints for table `parentapp_entrolment`
--
ALTER TABLE `parentapp_entrolment`
  ADD CONSTRAINT `parentapp_entrolment_batch_id_id_53f42eaf_fk_teacherapp_batch_id` FOREIGN KEY (`batch_id_id`) REFERENCES `teacherapp_batch` (`id`),
  ADD CONSTRAINT `parentapp_entrolment_category_id_6dffff21_fk_adminapp_` FOREIGN KEY (`category_id`) REFERENCES `adminapp_category` (`id`),
  ADD CONSTRAINT `parentapp_entrolment_child_id_faf3c3ee_fk_parentapp_child_id` FOREIGN KEY (`child_id`) REFERENCES `parentapp_child` (`id`);

--
-- Constraints for table `parentapp_payment`
--
ALTER TABLE `parentapp_payment`
  ADD CONSTRAINT `parentapp_payment_entrolment_id_7922e3ba_fk_parentapp` FOREIGN KEY (`entrolment_id`) REFERENCES `parentapp_entrolment` (`id`);

--
-- Constraints for table `parentapp_teacherreview`
--
ALTER TABLE `parentapp_teacherreview`
  ADD CONSTRAINT `parentapp_teacherrev_teacher_id_ed76c96e_fk_homeapp_t` FOREIGN KEY (`teacher_id`) REFERENCES `homeapp_teacher` (`id`),
  ADD CONSTRAINT `parentapp_teacherreview_child_id_3bfa2bbc_fk_parentapp_child_id` FOREIGN KEY (`child_id`) REFERENCES `parentapp_child` (`id`),
  ADD CONSTRAINT `parentapp_teacherreview_parent_id_250b0176_fk_homeapp_parent_id` FOREIGN KEY (`parent_id`) REFERENCES `homeapp_parent` (`id`);

--
-- Constraints for table `teacherapp_batch`
--
ALTER TABLE `teacherapp_batch`
  ADD CONSTRAINT `teacherapp_batch_teacher_id_d0e6b87f_fk_homeapp_teacher_id` FOREIGN KEY (`teacher_id`) REFERENCES `homeapp_teacher` (`id`);

--
-- Constraints for table `teacherapp_batchschedule`
--
ALTER TABLE `teacherapp_batchschedule`
  ADD CONSTRAINT `teacherapp_batchsche_batch_id_e8eb3925_fk_teacherap` FOREIGN KEY (`batch_id`) REFERENCES `teacherapp_batch` (`id`),
  ADD CONSTRAINT `teacherapp_batchschedule_day_id_70a54d41_fk_teacherapp_days_id` FOREIGN KEY (`day_id`) REFERENCES `teacherapp_days` (`id`);

--
-- Constraints for table `teacherapp_progress`
--
ALTER TABLE `teacherapp_progress`
  ADD CONSTRAINT `teacherapp_progress_batch_id_44ad6710_fk_teacherapp_batch_id` FOREIGN KEY (`batch_id`) REFERENCES `teacherapp_batch` (`id`),
  ADD CONSTRAINT `teacherapp_progress_child_id_7233ad8c_fk_parentapp_child_id` FOREIGN KEY (`child_id`) REFERENCES `parentapp_child` (`id`);

--
-- Constraints for table `teacherapp_shedule`
--
ALTER TABLE `teacherapp_shedule`
  ADD CONSTRAINT `teacherapp_shedule_batch_id_9f9037a0_fk_teacherapp_batch_id` FOREIGN KEY (`batch_id`) REFERENCES `teacherapp_batch` (`id`);

--
-- Constraints for table `teacherapp_teacherfee`
--
ALTER TABLE `teacherapp_teacherfee`
  ADD CONSTRAINT `teacherapp_teacherfee_teacher_id_88d8a879_fk_homeapp_teacher_id` FOREIGN KEY (`teacher_id`) REFERENCES `homeapp_teacher` (`id`);

--
-- Constraints for table `teacherapp_teacherlocation`
--
ALTER TABLE `teacherapp_teacherlocation`
  ADD CONSTRAINT `teacherapp_teacherlo_teacher_id_fbcfce4a_fk_homeapp_t` FOREIGN KEY (`teacher_id`) REFERENCES `homeapp_teacher` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
