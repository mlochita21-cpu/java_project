# java_project

# Smart Electricity Billing System

A Java-based web application developed to manage electricity consumers, generate bills, and simplify electricity billing operations. This project is built using Java Servlets, JSP, JDBC, MySQL, Maven, and Apache Tomcat.

---

## Features

* User Login Authentication
* Add New Consumer Details
* Generate Electricity Bills
* Store Consumer and Billing Information in MySQL
* MVC Architecture Implementation
* DAO Pattern for Database Operations

---

## Technologies Used

* Java
* JSP & Servlets
* JDBC
* MySQL
* Maven
* Apache Tomcat
* HTML/CSS

---

## Project Structure

```bash
SmartElectricityBillingSystem/
│
├── src/main/java
│   ├── controller
│   ├── dao
│   ├── model
│   └── util
│
├── src/main/webapp
│   ├── login.jsp
│   ├── dashboard.jsp
│   ├── addConsumer.jsp
│   └── generateBill.jsp
│
└── pom.xml
```

---

## Database Configuration

Create a MySQL database:

```sql
CREATE DATABASE electricitydb;
```

Update database credentials in:

```java
DBConnection.java
```

```java
String url = "jdbc:mysql://localhost:3306/electricitydb";
String username = "root";
String password = "root";
```

---

## How to Run the Project

### Prerequisites

* Java JDK 8+
* Apache Tomcat
* MySQL Server
* Maven

### Steps

1. Clone the repository

```bash
git clone https://github.com/your-username/SmartElectricityBillingSystem.git
```

2. Open the project in Eclipse/IntelliJ IDEA

3. Configure Apache Tomcat Server

4. Import MySQL database

5. Run the project on server

6. Open browser and visit:

```bash
http://localhost:8080/SmartElectricityBillingSystem
```

---

## Modules

### Admin/Login Module

* Secure login authentication

### Consumer Module

* Add consumer details
* View consumer information

### Billing Module

* Generate electricity bills
* Store billing records

---

## Future Enhancements

* Online Bill Payment
* Email Notifications
* Responsive UI Design
* Bill Download as PDF
* Admin Dashboard Analytics

---

## Contributors

* Mylavarapu Lochitha
* Vanna Sahana

---

## License

This project is developed for educational and learning purposes.
