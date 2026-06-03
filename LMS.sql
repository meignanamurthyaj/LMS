use employee_db;

CREATE TABLE Employee_Details(
    Employee_ID INT PRIMARY KEY,
    Employee_Name VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    Department VARCHAR(100),
    Joining_Date DATE
);

CREATE TABLE Leave_Request_Table(
    Leave_ID INT AUTO_INCREMENT PRIMARY KEY,
    Employee_ID INT,
    Leave_Type VARCHAR(50),
    Start_Date DATE,
    End_Date DATE,
    Reason TEXT,
    Status ENUM('Pending','Approved','Rejected')
    DEFAULT 'Pending',

    FOREIGN KEY(Employee_ID) REFERENCES Employee_Details(Employee_ID) ON DELETE CASCADE
);

CREATE TABLE Admin(
    Admin_ID INT PRIMARY KEY,
    Admin_Name VARCHAR(100),
    Email VARCHAR(100)
);

INSERT INTO Employee_Details(Employee_ID, Employee_Name, Email, Department,Joining_Date) VALUES
(1, "Varun", "varun@gmail.com", "Sales", "2022-06-01"),
(2, "Kavin", "kavin@gmail.com", "Accounts", "2020-02-01"),
(3, "Pavin", "pavin@gmail.com", "HR", "2021-06-01"),
(4, "Praveen", "praveen@gmail.com", "Management", "2023-03-06"),
(5, "Surya", "surya@gmail.com", "Accounts", "2020-09-15")
;

INSERT INTO Leave_Request_Table(Employee_ID, Leave_Type, Start_Date, End_Date, Reason) VALUES
(2, "Sick Leave", "2026-06-03", "2026-06-05", "Fever");

INSERT INTO Admin(Admin_ID, Admin_Name, Email) VALUES
(1,"Adminstration", "adminstration@gmail.com");


select * from Employee_Details;
select * from Leave_Request_Table;
select * from Admin;
