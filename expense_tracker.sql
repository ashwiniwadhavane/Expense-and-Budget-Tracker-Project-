-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: expense_tracker
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `budget`
--

DROP TABLE IF EXISTS `budget`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `budget` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_email` varchar(150) DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `month` int DEFAULT NULL,
  `year` int DEFAULT NULL,
  `amount` float DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `budget`
--

LOCK TABLES `budget` WRITE;
/*!40000 ALTER TABLE `budget` DISABLE KEYS */;
INSERT INTO `budget` VALUES (1,'ash@example.com','Food',12,2025,3500),(2,'ash@example.com','Transport',12,2025,1000),(3,'ash@example.com','Shopping',12,2025,1000),(4,'ash@example.com','Bills',12,2025,1000),(5,'ash@example.com','Other',12,2025,4000),(6,'ash@example.com',NULL,12,2025,10000),(7,'ash@example.com','Food',11,2025,3000),(8,'ash@example.com','Transport',11,2025,1500),(9,'ash@example.com','Shopping',11,2025,2500),(10,'ash@example.com','Bills',11,2025,2000),(11,'ash@example.com','Other',11,2025,1000),(12,'ash@example.com',NULL,11,2025,10000),(13,'ash@example.com','Food',10,2025,5000),(14,'ash@example.com','Transport',10,2025,2500),(15,'ash@example.com','Shopping',10,2025,3500),(16,'ash@example.com','Bills',10,2025,3000),(17,'ash@example.com','Other',10,2025,1000),(18,'ash@example.com','Food',1,2026,3000),(19,'ash@example.com','Transport',1,2026,500),(20,'ash@example.com','Shopping',1,2026,1000),(21,'ash@example.com','Bills',1,2026,1000),(22,'ash@example.com','Other',1,2026,2000);
/*!40000 ALTER TABLE `budget` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `notification`
--

DROP TABLE IF EXISTS `notification`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `notification` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_email` varchar(150) DEFAULT NULL,
  `message` varchar(255) DEFAULT NULL,
  `is_read` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `notification`
--

LOCK TABLES `notification` WRITE;
/*!40000 ALTER TABLE `notification` DISABLE KEYS */;
INSERT INTO `notification` VALUES (1,'ash@example.com','Expense of ₹60.0 added',1,'2025-12-31 13:53:10'),(2,'ash@example.com','Expense of ₹200.0 added',1,'2025-12-31 13:57:56'),(3,'ash@example.com','Expense of ₹500.0 added',1,'2025-12-31 14:06:47'),(4,'ash@example.com','⚠️ Food budget crossed 80%',1,'2025-12-31 14:06:47'),(5,'ash@example.com','Income of ₹15000.0 credited',1,'2026-01-01 13:34:36'),(6,'ash@example.com','Expense of ₹150.0 added',1,'2026-01-01 13:35:03'),(7,'ash@example.com','⚠️ You have exceeded your monthly budget',1,'2026-01-01 13:35:03'),(8,'ash@example.com','Expense of ₹550.0 added',1,'2026-01-01 13:39:45'),(9,'ash@example.com','Income of ₹1000.0 credited',1,'2026-01-02 05:29:26');
/*!40000 ALTER TABLE `notification` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `savings_goal`
--

DROP TABLE IF EXISTS `savings_goal`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `savings_goal` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_email` varchar(150) DEFAULT NULL,
  `target_amount` float DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_email` (`user_email`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `savings_goal`
--

LOCK TABLES `savings_goal` WRITE;
/*!40000 ALTER TABLE `savings_goal` DISABLE KEYS */;
INSERT INTO `savings_goal` VALUES (1,'ash@example.com',100000,'2025-12-31 14:22:38');
/*!40000 ALTER TABLE `savings_goal` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `transaction`
--

DROP TABLE IF EXISTS `transaction`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `transaction` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_email` varchar(150) DEFAULT NULL,
  `type` varchar(20) DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `description` varchar(255) DEFAULT NULL,
  `amount` float DEFAULT NULL,
  `created_at` date DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=153 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `transaction`
--

LOCK TABLES `transaction` WRITE;
/*!40000 ALTER TABLE `transaction` DISABLE KEYS */;
INSERT INTO `transaction` VALUES (2,'ash@example.com','expense','Transport','bus',50,'2025-12-25'),(4,'abc@example.com','income','Bonus','bonus',10000,'2025-12-26'),(5,'ash@example.com','expense','Food','Dinner',200,'2025-12-27'),(51,'ash@example.com','expense','Food','Breakfast',120,'2025-11-01'),(52,'ash@example.com','expense','Food','Lunch',180,'2025-11-01'),(53,'ash@example.com','expense','Food','Dinner',200,'2025-11-02'),(54,'ash@example.com','expense','Food','Snacks',90,'2025-11-03'),(55,'ash@example.com','expense','Food','Lunch',160,'2025-11-04'),(56,'ash@example.com','expense','Food','Dinner',210,'2025-11-05'),(57,'ash@example.com','expense','Food','Street food',80,'2025-11-06'),(58,'ash@example.com','expense','Food','Groceries',450,'2025-11-07'),(59,'ash@example.com','expense','Food','Cafe',150,'2025-11-08'),(60,'ash@example.com','expense','Transport','Bus',50,'2025-11-01'),(61,'ash@example.com','expense','Transport','Auto',70,'2025-11-02'),(62,'ash@example.com','expense','Transport','Fuel',300,'2025-11-03'),(63,'ash@example.com','expense','Transport','Cab',180,'2025-11-05'),(64,'ash@example.com','expense','Transport','Bus',50,'2025-11-06'),(65,'ash@example.com','expense','Transport','Metro',90,'2025-11-07'),(66,'ash@example.com','expense','Transport','Fuel',320,'2025-11-10'),(67,'ash@example.com','expense','Shopping','Clothes',600,'2025-11-04'),(68,'ash@example.com','expense','Shopping','Footwear',550,'2025-11-09'),(69,'ash@example.com','expense','Shopping','Online order',420,'2025-11-12'),(70,'ash@example.com','expense','Shopping','Accessories',300,'2025-11-14'),(71,'ash@example.com','expense','Shopping','Gift',350,'2025-11-18'),(72,'ash@example.com','expense','Bills','Electricity',650,'2025-11-05'),(73,'ash@example.com','expense','Bills','Internet',500,'2025-11-06'),(74,'ash@example.com','expense','Bills','Mobile Recharge',299,'2025-11-08'),(75,'ash@example.com','expense','Bills','Water Bill',250,'2025-11-10'),(76,'ash@example.com','expense','Bills','Gas',450,'2025-11-15'),(77,'ash@example.com','expense','Other','Movie',300,'2025-11-11'),(78,'ash@example.com','expense','Other','Subscription',199,'2025-11-13'),(79,'ash@example.com','expense','Other','Doctor',400,'2025-11-16'),(81,'ash@example.com','expense','Other','Parking',120,'2025-11-22'),(86,'ash@example.com','expense','Food','Breakfast',120,'2025-12-01'),(87,'ash@example.com','expense','Food','Lunch',180,'2025-12-01'),(88,'ash@example.com','expense','Food','Dinner',220,'2025-12-02'),(89,'ash@example.com','expense','Food','Snacks',90,'2025-12-03'),(90,'ash@example.com','expense','Food','Lunch',170,'2025-12-05'),(91,'ash@example.com','expense','Food','Dinner',230,'2025-12-07'),(92,'ash@example.com','expense','Food','Groceries',500,'2025-12-08'),(93,'ash@example.com','expense','Food','Cafe',160,'2025-12-10'),(94,'ash@example.com','expense','Food','Street food',120,'2025-12-12'),(95,'ash@example.com','expense','Food','Dinner',260,'2025-12-15'),(96,'ash@example.com','expense','Food','Snacks',200,'2025-12-18'),(97,'ash@example.com','expense','Transport','Bus',50,'2025-12-01'),(98,'ash@example.com','expense','Transport','Auto',80,'2025-12-02'),(100,'ash@example.com','expense','Transport','Metro',90,'2025-12-06'),(102,'ash@example.com','expense','Transport','Bus',60,'2025-12-11'),(105,'ash@example.com','expense','Transport','Auto',80,'2025-12-20'),(106,'ash@example.com','expense','Transport','Metro',260,'2025-12-22'),(107,'ash@example.com','expense','Shopping','Clothes',750,'2025-12-05'),(108,'ash@example.com','expense','Shopping','Online shopping',420,'2025-12-13'),(109,'ash@example.com','expense','Shopping','Footwear',580,'2025-12-16'),(110,'ash@example.com','expense','Shopping','Accessories',300,'2025-12-19'),(111,'ash@example.com','expense','Bills','Electricity bill',700,'2025-12-05'),(112,'ash@example.com','expense','Bills','Internet',550,'2025-12-06'),(113,'ash@example.com','expense','Bills','Mobile recharge',300,'2025-12-08'),(115,'ash@example.com','expense','Other','Movie',300,'2025-12-07'),(116,'ash@example.com','expense','Other','Subscription',199,'2025-12-10'),(117,'ash@example.com','expense','Other','Doctor visit',450,'2025-12-15'),(118,'ash@example.com','expense','Other','Gift',350,'2025-12-18'),(120,'ash@example.com','income','Other','Bonus',2000,'2025-12-10'),(121,'ash@example.com','expense','Food','lunch',150,'2025-12-30'),(122,'ash@example.com','income','Salary','Salary',30000,'2025-12-05'),(123,'ash@example.com','income','Salary','Salary',50000,'2025-11-02'),(126,'ash@example.com','expense','Food','Groceries',3500,'2025-10-02'),(128,'ash@example.com','expense','Food','Snacks & Coffee',950,'2025-10-12'),(131,'ash@example.com','expense','Transport','Cab Ride',900,'2025-10-18'),(133,'ash@example.com','expense','Shopping','Online Order',3100,'2025-10-14'),(136,'ash@example.com','expense','Bills','Mobile Recharge',699,'2025-10-09'),(137,'ash@example.com','expense','Bills','Internet Bill',1299,'2025-10-16'),(139,'ash@example.com','expense','Other','Movie Night',600,'2025-10-20'),(140,'ash@example.com','expense','Other','Gift Purchase',1500,'2025-10-27'),(142,'test@example.com','income','Salary','October Salary',45000,'2025-10-01'),(143,'test@example.com','income','Salary','October Salary',45000,'2025-10-01'),(145,'ash@example.com','income','Salary','Salary',45000,'2025-10-01'),(146,'ash@example.com','expense','Food','coconut water',60,'2025-12-31'),(147,'ash@example.com','expense','Transport','auto',200,'2025-12-31'),(148,'ash@example.com','expense','Food','Dinner',500,'2025-12-31'),(149,'ash@example.com','income','Other','Salary',15000,'2026-01-01'),(150,'ash@example.com','expense','Food','breakfast',150,'2026-01-01'),(151,'ash@example.com','expense','Shopping','shoes',550,'2026-01-01');
/*!40000 ALTER TABLE `transaction` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(150) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (1,'ash','ash@example.com','scrypt:32768:8:1$cG7DDIqFyBsIk2qO$3e9569e56f8a7791a0360d48518c77f129d4fa4c161dc24ded54baa3f0d78270482887836e5775b354f915ae016352ac505a805cc1fe843259496bdfa8a0482a'),(2,'abc','abc@example.com','scrypt:32768:8:1$AudPyOXX8nSbcXmw$b1c5e0fe9f9f1b3bf72daee9601cb3ec708792494ad86da48e58c0c555b445985776cd3b2646b5855822660cb2a8ed4cca372d6182e0615cb3c5cbedb9b5f37e'),(3,'shreya','shreya@example.com','scrypt:32768:8:1$95dAiGtseN2cnc5C$ab61167b0185d4e63bbef81b102ca6b7ded800d7a20b8c1ab4171382867b3edb887f7f4143bc044686605299739ecf23c876aa3cb79f37cd1225d92491534a75'),(4,'riya','riya@example.com','scrypt:32768:8:1$YLcriV5niDot9DMC$a0228582a58d96d0e5b97ff90e0e0d43fd61c9b1deb161dc6f4c25cb762334a647c6afdfccea0fbaf2216e520aca0323075172510b1ba84dadacda558f07a78e');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-02-25 19:43:03
