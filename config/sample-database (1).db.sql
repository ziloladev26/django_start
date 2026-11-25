BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "accounts" (
	"account_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("account_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "actors" (
	"actor_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("actor_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "artists" (
	"artist_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("artist_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "authors" (
	"author_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("author_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "barcodes" (
	"barcode_id"	INTEGER NOT NULL UNIQUE,
	"product_id"	INTEGER NOT NULL,
	"code"	TEXT NOT NULL,
	PRIMARY KEY("barcode_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "books" (
	"book_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("book_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "cars" (
	"car_id"	INTEGER NOT NULL UNIQUE,
	"model"	TEXT NOT NULL,
	PRIMARY KEY("car_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "countries" (
	"country_id"	text NOT NULL,
	"country_name"	text NOT NULL,
	"region_id"	INTEGER NOT NULL,
	PRIMARY KEY("country_id" ASC),
	FOREIGN KEY("region_id") REFERENCES "regions"("region_id") ON DELETE CASCADE ON UPDATE CASCADE
);
CREATE TABLE IF NOT EXISTS "courses" (
	"course_id"	INTEGER NOT NULL UNIQUE,
	"title"	TEXT NOT NULL,
	PRIMARY KEY("course_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "customers" (
	"customer_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("customer_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "departments" (
	"department_id"	INTEGER NOT NULL,
	"department_name"	text NOT NULL,
	"location_id"	INTEGER NOT NULL,
	PRIMARY KEY("department_id" AUTOINCREMENT),
	FOREIGN KEY("location_id") REFERENCES "locations"("location_id") ON DELETE CASCADE ON UPDATE CASCADE
);
CREATE TABLE IF NOT EXISTS "dependents" (
	"dependent_id"	INTEGER NOT NULL,
	"first_name"	text NOT NULL,
	"last_name"	text NOT NULL,
	"relationship"	text NOT NULL,
	"employee_id"	INTEGER NOT NULL,
	PRIMARY KEY("dependent_id" AUTOINCREMENT),
	FOREIGN KEY("employee_id") REFERENCES "employees"("employee_id") ON DELETE CASCADE ON UPDATE CASCADE
);
CREATE TABLE IF NOT EXISTS "doctors" (
	"doctor_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("doctor_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "employees" (
	"employee_id"	INTEGER NOT NULL,
	"first_name"	text NOT NULL,
	"last_name"	text NOT NULL,
	"email"	NUMERIC NOT NULL,
	"phone_number"	NUMERIC,
	"hire_date"	INTEGER NOT NULL,
	"job_id"	INTEGER NOT NULL,
	"salary"	double NOT NULL,
	"manager_id"	INTEGER,
	"department_id"	INTEGER NOT NULL,
	PRIMARY KEY("employee_id","phone_number","manager_id"),
	FOREIGN KEY("department_id") REFERENCES "departments"("department_id") ON DELETE CASCADE ON UPDATE CASCADE,
	FOREIGN KEY("job_id") REFERENCES "jobs"("job_id") ON DELETE CASCADE ON UPDATE CASCADE,
	FOREIGN KEY("manager_id") REFERENCES "employees"("employee_id") ON DELETE CASCADE ON UPDATE CASCADE
);
CREATE TABLE IF NOT EXISTS "jobs" (
	"job_id"	INTEGER NOT NULL,
	"job_title"	text NOT NULL,
	"min_salary"	double NOT NULL,
	"max_salary"	double NOT NULL,
	PRIMARY KEY("job_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "locations" (
	"location_id"	INTEGER NOT NULL,
	"street_address"	text,
	"postal_code"	text,
	"city"	text NOT NULL,
	"state_province"	text,
	"country_id"	INTEGER NOT NULL,
	PRIMARY KEY("location_id" AUTOINCREMENT),
	FOREIGN KEY("country_id") REFERENCES "countries"("country_id") ON DELETE CASCADE ON UPDATE CASCADE
);
CREATE TABLE IF NOT EXISTS "movies" (
	"movie_id"	INTEGER NOT NULL UNIQUE,
	"title"	TEXT NOT NULL,
	PRIMARY KEY("movie_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "numbers" (
	"id"	INTEGER NOT NULL UNIQUE,
	"accound_id"	INTEGER NOT NULL,
	"number"	TEXT NOT NULL,
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "orders" (
	"order_id"	INTEGER NOT NULL UNIQUE,
	"cutomer_id"	INTEGER NOT NULL,
	PRIMARY KEY("order_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "pages" (
	"pege_id"	INTEGER NOT NULL UNIQUE,
	"title"	TEXT NOT NULL,
	PRIMARY KEY("pege_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "participants" (
	"participant_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("participant_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "patients" (
	"patient_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("patient_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "plates" (
	"plate_id"	INTEGER NOT NULL UNIQUE,
	"car_id"	INTEGER NOT NULL,
	"number"	TEXT NOT NULL,
	PRIMARY KEY("plate_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "playlists" (
	"playlist_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("playlist_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "posts" (
	"post_id"	INTEGER NOT NULL UNIQUE,
	"user_id"	INTEGER NOT NULL,
	PRIMARY KEY("post_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "products" (
	"product_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("product_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "regions" (
	"region_id"	INTEGER NOT NULL,
	"region_name"	text NOT NULL,
	PRIMARY KEY("region_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "sessions" (
	"session_id"	INTEGER NOT NULL UNIQUE,
	"title"	TEXT NOT NULL,
	PRIMARY KEY("session_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "sqlite_stat4" (
	"tbl"	,
	"idx"	,
	"neq"	,
	"nlt"	,
	"ndlt"	,
	"sample"	
);
CREATE TABLE IF NOT EXISTS "students" (
	"student_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("student_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "tasks" (
	"task_id"	INTEGER NOT NULL UNIQUE,
	"manager_id"	INTEGER NOT NULL,
	PRIMARY KEY("task_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "urls" (
	"url_id"	INTEGER NOT NULL UNIQUE,
	"page_id"	INTEGER NOT NULL,
	"url"	TEXT NOT NULL,
	PRIMARY KEY("url_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "users" (
	"user_id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT NOT NULL,
	PRIMARY KEY("user_id" AUTOINCREMENT)
);
INSERT INTO "accounts" VALUES (1,'Ali');
INSERT INTO "accounts" VALUES (2,'Vali');
INSERT INTO "accounts" VALUES (3,'Olim');
INSERT INTO "accounts" VALUES (4,'Sardor');
INSERT INTO "accounts" VALUES (5,'Jasur');
INSERT INTO "accounts" VALUES (6,'Dilshod');
INSERT INTO "accounts" VALUES (7,'Bekzod');
INSERT INTO "accounts" VALUES (8,'Aziz');
INSERT INTO "accounts" VALUES (9,'Kamol');
INSERT INTO "accounts" VALUES (10,'Sherzod');
INSERT INTO "actors" VALUES (1,'Leonardo DiCaprio');
INSERT INTO "actors" VALUES (2,'Brad Pitt');
INSERT INTO "actors" VALUES (3,'Tom Cruize');
INSERT INTO "actors" VALUES (4,'Johnny Depp');
INSERT INTO "actors" VALUES (5,'Will Smith');
INSERT INTO "actors" VALUES (6,'Robert Downey Jr');
INSERT INTO "actors" VALUES (7,'Chris Evans');
INSERT INTO "actors" VALUES (8,'Chris Hemsworth');
INSERT INTO "actors" VALUES (9,'Keanu Reeves');
INSERT INTO "actors" VALUES (10,'Dway Johnson');
INSERT INTO "artists" VALUES (0,'Eminem');
INSERT INTO "artists" VALUES (2,'Rihanna');
INSERT INTO "artists" VALUES (3,'Darke');
INSERT INTO "artists" VALUES (4,'Adele');
INSERT INTO "artists" VALUES (5,'Ed Sheeran');
INSERT INTO "artists" VALUES (6,'Taylor Swift');
INSERT INTO "artists" VALUES (7,'Buruno Mars');
INSERT INTO "artists" VALUES (8,'  The Weeknd');
INSERT INTO "artists" VALUES (9,'Billie Eilish');
INSERT INTO "artists" VALUES (10,'Justin Bieber');
INSERT INTO "authors" VALUES (1,'J.K.Rowling');
INSERT INTO "authors" VALUES (2,'George Orwell');
INSERT INTO "authors" VALUES (3,'Paulo Coelho');
INSERT INTO "authors" VALUES (4,'Dan Brown');
INSERT INTO "authors" VALUES (5,'Mark Twain');
INSERT INTO "authors" VALUES (6,'Ernest Hemingway');
INSERT INTO "authors" VALUES (7,'Lev Tolstoy');
INSERT INTO "authors" VALUES (8,'Fyodor Dostoevsky');
INSERT INTO "authors" VALUES (9,'Jane Austen');
INSERT INTO "authors" VALUES (10,'Agatha Christie');
INSERT INTO "barcodes" VALUES (1,1,'UZB100001');
INSERT INTO "barcodes" VALUES (2,2,'UZB100002');
INSERT INTO "barcodes" VALUES (3,3,'UZB100003');
INSERT INTO "barcodes" VALUES (4,4,'UZB100004');
INSERT INTO "barcodes" VALUES (5,5,'UZB100005');
INSERT INTO "barcodes" VALUES (6,6,'UZB100006');
INSERT INTO "barcodes" VALUES (7,7,'UZB100007');
INSERT INTO "barcodes" VALUES (8,8,'UZB100008');
INSERT INTO "barcodes" VALUES (9,9,'UZB100009');
INSERT INTO "barcodes" VALUES (10,10,'UZB100010');
INSERT INTO "books" VALUES (1,'Harry Poter');
INSERT INTO "books" VALUES (2,'1984');
INSERT INTO "books" VALUES (3,'Alchemist');
INSERT INTO "books" VALUES (4,'Da Vinci Code');
INSERT INTO "books" VALUES (5,'Tom Sawyer');
INSERT INTO "books" VALUES (6,'Old Man and the Sea');
INSERT INTO "books" VALUES (7,'War and Peace');
INSERT INTO "books" VALUES (8,'Crime and Punishment');
INSERT INTO "books" VALUES (9,'Pride and Prejudice');
INSERT INTO "books" VALUES (10,'Murder on the Orient Express');
INSERT INTO "cars" VALUES (1,'Chevolet Cobalt');
INSERT INTO "cars" VALUES (2,'Chevrolet Nexia');
INSERT INTO "cars" VALUES (3,'Chevrolet Malibu');
INSERT INTO "cars" VALUES (4,'Chevrolet Tracker');
INSERT INTO "cars" VALUES (5,'Kia K5');
INSERT INTO "cars" VALUES (6,'Hyundai Elantra');
INSERT INTO "cars" VALUES (7,'Toyota Corolla');
INSERT INTO "cars" VALUES (8,'Toyota Camry');
INSERT INTO "cars" VALUES (9,'BMW X5');
INSERT INTO "cars" VALUES (10,'Mercedes-Benz E-Class');
INSERT INTO "countries" VALUES ('AR','Argentina',2);
INSERT INTO "countries" VALUES ('AU','Australia',3);
INSERT INTO "countries" VALUES ('BE','Belgium',1);
INSERT INTO "countries" VALUES ('BR','Brazil',2);
INSERT INTO "countries" VALUES ('CA','Canada',2);
INSERT INTO "countries" VALUES ('CH','Switzerland',1);
INSERT INTO "countries" VALUES ('CN','China',3);
INSERT INTO "countries" VALUES ('DE','Germany',1);
INSERT INTO "countries" VALUES ('DK','Denmark',1);
INSERT INTO "countries" VALUES ('EG','Egypt',4);
INSERT INTO "countries" VALUES ('FR','France',1);
INSERT INTO "countries" VALUES ('HK','HongKong',3);
INSERT INTO "countries" VALUES ('IL','Israel',4);
INSERT INTO "countries" VALUES ('IN','India',3);
INSERT INTO "countries" VALUES ('IT','Italy',1);
INSERT INTO "countries" VALUES ('JP','Japan',3);
INSERT INTO "countries" VALUES ('KW','Kuwait',4);
INSERT INTO "countries" VALUES ('MX','Mexico',2);
INSERT INTO "countries" VALUES ('NG','Nigeria',4);
INSERT INTO "countries" VALUES ('NL','Netherlands',1);
INSERT INTO "countries" VALUES ('SG','Singapore',3);
INSERT INTO "countries" VALUES ('UK','United Kingdom',1);
INSERT INTO "countries" VALUES ('US','United States of America',2);
INSERT INTO "countries" VALUES ('ZM','Zambia',4);
INSERT INTO "countries" VALUES ('ZW','Zimbabwe',4);
INSERT INTO "courses" VALUES (1,'Python dasturlash');
INSERT INTO "courses" VALUES (2,'Web dasturlash');
INSERT INTO "courses" VALUES (3,'Ma`lumotlar bazasi(SQL)');
INSERT INTO "courses" VALUES (4,'Sun`iy intellekt asoslari');
INSERT INTO "courses" VALUES (5,'Data Science');
INSERT INTO "courses" VALUES (6,'Mobil ilovalar yaratish ');
INSERT INTO "courses" VALUES (7,'Frontend(HTML,CSS,JS)');
INSERT INTO "courses" VALUES (8,'Backend(Django,flask)');
INSERT INTO "courses" VALUES (9,'Kiberxavsizlik');
INSERT INTO "courses" VALUES (10,'Algoritmlar va ma`lumotlar tuzilmalar');
INSERT INTO "customers" VALUES (1,'Ali Valiyev');
INSERT INTO "customers" VALUES (2,'Dilshod Karimov');
INSERT INTO "customers" VALUES (3,'Malika Tursunova');
INSERT INTO "customers" VALUES (4,'    Jasur Raximonov');
INSERT INTO "customers" VALUES (5,'Zarina Qodirova');
INSERT INTO "customers" VALUES (6,'Bekzod Islomov');
INSERT INTO "customers" VALUES (7,'Shaxnoza Abdullayeva');
INSERT INTO "customers" VALUES (8,'Oybek Xasanov');
INSERT INTO "customers" VALUES (9,'Nigora Ergasheva');
INSERT INTO "customers" VALUES (10,'Sardor Yo`ldashev');
INSERT INTO "departments" VALUES (1,'Administration',1700);
INSERT INTO "departments" VALUES (2,'Marketing',1800);
INSERT INTO "departments" VALUES (3,'Purchasing',1700);
INSERT INTO "departments" VALUES (4,'Human Resources',2400);
INSERT INTO "departments" VALUES (5,'Shipping',1500);
INSERT INTO "departments" VALUES (6,'IT',1400);
INSERT INTO "departments" VALUES (7,'Public Relations',2700);
INSERT INTO "departments" VALUES (8,'Sales',2500);
INSERT INTO "departments" VALUES (9,'Executive',1700);
INSERT INTO "departments" VALUES (10,'Finance',1700);
INSERT INTO "departments" VALUES (11,'Accounting',1700);
INSERT INTO "dependents" VALUES (2,'Nick','Higgins','Child',205);
INSERT INTO "dependents" VALUES (3,'Ed','Whalen','Child',200);
INSERT INTO "dependents" VALUES (4,'Jennifer','King','Child',100);
INSERT INTO "dependents" VALUES (5,'Johnny','Kochhar','Child',101);
INSERT INTO "dependents" VALUES (6,'Bette','De Haan','Child',102);
INSERT INTO "dependents" VALUES (7,'Grace','Faviet','Child',109);
INSERT INTO "dependents" VALUES (8,'Matthew','Chen','Child',110);
INSERT INTO "dependents" VALUES (9,'Joe','Sciarra','Child',111);
INSERT INTO "dependents" VALUES (10,'Christian','Urman','Child',112);
INSERT INTO "dependents" VALUES (11,'Zero','Popp','Child',113);
INSERT INTO "dependents" VALUES (12,'Karl','Greenberg','Child',108);
INSERT INTO "dependents" VALUES (13,'Uma','Mavris','Child',203);
INSERT INTO "dependents" VALUES (14,'Vivien','Hunold','Child',103);
INSERT INTO "dependents" VALUES (15,'Cuba','Ernst','Child',104);
INSERT INTO "dependents" VALUES (16,'Fred','Austin','Child',105);
INSERT INTO "dependents" VALUES (17,'Helen','Pataballa','Child',106);
INSERT INTO "dependents" VALUES (18,'Dan','Lorentz','Child',107);
INSERT INTO "dependents" VALUES (19,'Bob','Hartstein','Child',201);
INSERT INTO "dependents" VALUES (20,'Lucille','Fay','Child',202);
INSERT INTO "dependents" VALUES (21,'Kirsten','Baer','Child',204);
INSERT INTO "dependents" VALUES (22,'Elvis','Khoo','Child',115);
INSERT INTO "dependents" VALUES (23,'Sandra','Baida','Child',116);
INSERT INTO "dependents" VALUES (24,'Cameron','Tobias','Child',117);
INSERT INTO "dependents" VALUES (25,'Kevin','Himuro','Child',118);
INSERT INTO "dependents" VALUES (26,'Rip','Colmenares','Child',119);
INSERT INTO "dependents" VALUES (27,'Julia','Raphaely','Child',114);
INSERT INTO "dependents" VALUES (28,'Woody','Russell','Child',145);
INSERT INTO "dependents" VALUES (29,'Alec','Partners','Child',146);
INSERT INTO "dependents" VALUES (30,'Sandra','Taylor','Child',176);
INSERT INTO "doctors" VALUES (1,'Dr Ali Valiyev');
INSERT INTO "doctors" VALUES (2,'Dr Malika Usmonova');
INSERT INTO "doctors" VALUES (3,'Dr Jasur Karimov');
INSERT INTO "doctors" VALUES (4,'Dr Dilnoza Axmedova');
INSERT INTO "doctors" VALUES (5,'Dr Bekzod Rahimov');
INSERT INTO "doctors" VALUES (6,'Dr Zarina Qodirova ');
INSERT INTO "doctors" VALUES (7,'Dr Sardor Tursunov');
INSERT INTO "doctors" VALUES (8,'Dr Shahnoza Ismoilova');
INSERT INTO "doctors" VALUES (9,'Dr Akmal Sobirov');
INSERT INTO "doctors" VALUES (10,'Dr Nodira Xasanova');
INSERT INTO "employees" VALUES (100,'Steven','King','steven.king@sqltutorial.org','515.123.4567','1987-06-17',4,24000.0,NULL,9);
INSERT INTO "employees" VALUES (101,'Neena','Kochhar','neena.kochhar@sqltutorial.org','515.123.4568','1989-09-21',5,17000.0,100,9);
INSERT INTO "employees" VALUES (102,'Lex','De Haan','lex.de haan@sqltutorial.org','515.123.4569','1993-01-13',5,17000.0,100,9);
INSERT INTO "employees" VALUES (103,'Alexander','Hunold','alexander.hunold@sqltutorial.org','590.423.4567','1990-01-03',9,9000.0,102,6);
INSERT INTO "employees" VALUES (104,'Bruce','Ernst','bruce.ernst@sqltutorial.org','590.423.4568','1991-05-21',9,6000.0,103,6);
INSERT INTO "employees" VALUES (105,'David','Austin','david.austin@sqltutorial.org','590.423.4569','1997-06-25',9,4800.0,103,6);
INSERT INTO "employees" VALUES (106,'Valli','Pataballa','valli.pataballa@sqltutorial.org','590.423.4560','1998-02-05',9,4800.0,103,6);
INSERT INTO "employees" VALUES (107,'Diana','Lorentz','diana.lorentz@sqltutorial.org','590.423.5567','1999-02-07',9,4200.0,103,6);
INSERT INTO "employees" VALUES (108,'Nancy','Greenberg','nancy.greenberg@sqltutorial.org','515.124.4569','1994-08-17',7,12000.0,101,10);
INSERT INTO "employees" VALUES (109,'Daniel','Faviet','daniel.faviet@sqltutorial.org','515.124.4169','1994-08-16',6,9000.0,108,10);
INSERT INTO "employees" VALUES (110,'John','Chen','john.chen@sqltutorial.org','515.124.4269','1997-09-28',6,8200.0,108,10);
INSERT INTO "employees" VALUES (111,'Ismael','Sciarra','ismael.sciarra@sqltutorial.org','515.124.4369','1997-09-30',6,7700.0,108,10);
INSERT INTO "employees" VALUES (112,'Jose Manuel','Urman','jose manuel.urman@sqltutorial.org','515.124.4469','1998-03-07',6,7800.0,108,10);
INSERT INTO "employees" VALUES (113,'Luis','Popp','luis.popp@sqltutorial.org','515.124.4567','1999-12-07',6,6900.0,108,10);
INSERT INTO "employees" VALUES (114,'Den','Raphaely','den.raphaely@sqltutorial.org','515.127.4561','1994-12-07',14,11000.0,100,3);
INSERT INTO "employees" VALUES (115,'Alexander','Khoo','alexander.khoo@sqltutorial.org','515.127.4562','1995-05-18',13,3100.0,114,3);
INSERT INTO "employees" VALUES (116,'Shelli','Baida','shelli.baida@sqltutorial.org','515.127.4563','1997-12-24',13,2900.0,114,3);
INSERT INTO "employees" VALUES (117,'Sigal','Tobias','sigal.tobias@sqltutorial.org','515.127.4564','1997-07-24',13,2800.0,114,3);
INSERT INTO "employees" VALUES (118,'Guy','Himuro','guy.himuro@sqltutorial.org','515.127.4565','1998-11-15',13,2600.0,114,3);
INSERT INTO "employees" VALUES (119,'Karen','Colmenares','karen.colmenares@sqltutorial.org','515.127.4566','1999-08-10',13,2500.0,114,3);
INSERT INTO "employees" VALUES (120,'Matthew','Weiss','matthew.weiss@sqltutorial.org','650.123.1234','1996-07-18',19,8000.0,100,5);
INSERT INTO "employees" VALUES (121,'Adam','Fripp','adam.fripp@sqltutorial.org','650.123.2234','1997-04-10',19,8200.0,100,5);
INSERT INTO "employees" VALUES (122,'Payam','Kaufling','payam.kaufling@sqltutorial.org','650.123.3234','1995-05-01',19,7900.0,100,5);
INSERT INTO "employees" VALUES (123,'Shanta','Vollman','shanta.vollman@sqltutorial.org','650.123.4234','1997-10-10',19,6500.0,100,5);
INSERT INTO "employees" VALUES (126,'Irene','Mikkilineni','irene.mikkilineni@sqltutorial.org','650.124.1224','1998-09-28',18,2700.0,120,5);
INSERT INTO "employees" VALUES (145,'John','Russell','john.russell@sqltutorial.org',NULL,'1996-10-01',15,14000.0,100,8);
INSERT INTO "employees" VALUES (146,'Karen','Partners','karen.partners@sqltutorial.org',NULL,'1997-01-05',15,13500.0,100,8);
INSERT INTO "employees" VALUES (176,'Jonathon','Taylor','jonathon.taylor@sqltutorial.org',NULL,'1998-03-24',16,8600.0,100,8);
INSERT INTO "employees" VALUES (177,'Jack','Livingston','jack.livingston@sqltutorial.org',NULL,'1998-04-23',16,8400.0,100,8);
INSERT INTO "employees" VALUES (178,'Kimberely','Grant','kimberely.grant@sqltutorial.org',NULL,'1999-05-24',16,7000.0,100,8);
INSERT INTO "employees" VALUES (179,'Charles','Johnson','charles.johnson@sqltutorial.org',NULL,'2000-01-04',16,6200.0,100,8);
INSERT INTO "employees" VALUES (192,'Sarah','Bell','sarah.bell@sqltutorial.org','650.501.1876','1996-02-04',17,4000.0,123,5);
INSERT INTO "employees" VALUES (193,'Britney','Everett','britney.everett@sqltutorial.org','650.501.2876','1997-03-03',17,3900.0,123,5);
INSERT INTO "employees" VALUES (200,'Jennifer','Whalen','jennifer.whalen@sqltutorial.org','515.123.4444','1987-09-17',3,4400.0,101,1);
INSERT INTO "employees" VALUES (201,'Michael','Hartstein','michael.hartstein@sqltutorial.org','515.123.5555','1996-02-17',10,13000.0,100,2);
INSERT INTO "employees" VALUES (202,'Pat','Fay','pat.fay@sqltutorial.org','603.123.6666','1997-08-17',11,6000.0,201,2);
INSERT INTO "employees" VALUES (203,'Susan','Mavris','susan.mavris@sqltutorial.org','515.123.7777','1994-06-07',8,6500.0,101,4);
INSERT INTO "employees" VALUES (204,'Hermann','Baer','hermann.baer@sqltutorial.org','515.123.8888','1994-06-07',12,10000.0,101,7);
INSERT INTO "employees" VALUES (205,'Shelley','Higgins','shelley.higgins@sqltutorial.org','515.123.8080','1994-06-07',2,12000.0,101,11);
INSERT INTO "jobs" VALUES (1,'Public Accountant',4200.0,9000.0);
INSERT INTO "jobs" VALUES (2,'Accounting Manager',8200.0,16000.0);
INSERT INTO "jobs" VALUES (3,'Administration Assistant',3000.0,6000.0);
INSERT INTO "jobs" VALUES (4,'President',20000.0,40000.0);
INSERT INTO "jobs" VALUES (5,'Administration Vice President',15000.0,30000.0);
INSERT INTO "jobs" VALUES (6,'Accountant',4200.0,9000.0);
INSERT INTO "jobs" VALUES (7,'Finance Manager',8200.0,16000.0);
INSERT INTO "jobs" VALUES (8,'Human Resources Representative',4000.0,9000.0);
INSERT INTO "jobs" VALUES (9,'Programmer',4000.0,10000.0);
INSERT INTO "jobs" VALUES (10,'Marketing Manager',9000.0,15000.0);
INSERT INTO "jobs" VALUES (11,'Marketing Representative',4000.0,9000.0);
INSERT INTO "jobs" VALUES (12,'Public Relations Representative',4500.0,10500.0);
INSERT INTO "jobs" VALUES (13,'Purchasing Clerk',2500.0,5500.0);
INSERT INTO "jobs" VALUES (14,'Purchasing Manager',8000.0,15000.0);
INSERT INTO "jobs" VALUES (15,'Sales Manager',10000.0,20000.0);
INSERT INTO "jobs" VALUES (16,'Sales Representative',6000.0,12000.0);
INSERT INTO "jobs" VALUES (17,'Shipping Clerk',2500.0,5500.0);
INSERT INTO "jobs" VALUES (18,'Stock Clerk',2000.0,5000.0);
INSERT INTO "jobs" VALUES (19,'Stock Manager',5500.0,8500.0);
INSERT INTO "locations" VALUES (1400,'2014 Jabberwocky Rd','26192','Southlake','Texas','US');
INSERT INTO "locations" VALUES (1500,'2011 Interiors Blvd','99236','South San Francisco','California','US');
INSERT INTO "locations" VALUES (1700,'2004 Charade Rd','98199','Seattle','Washington','US');
INSERT INTO "locations" VALUES (1800,'147 Spadina Ave','M5V 2L7','Toronto','Ontario','CA');
INSERT INTO "locations" VALUES (2400,'8204 Arthur St',NULL,'London',NULL,'UK');
INSERT INTO "locations" VALUES (2500,'Magdalen Centre, The Oxford Science Park','OX9 9ZB','Oxford','Oxford','UK');
INSERT INTO "locations" VALUES (2700,'Schwanthalerstr. 7031','80925','Munich','Bavaria','DE');
INSERT INTO "movies" VALUES (1,'Titanic');
INSERT INTO "movies" VALUES (2,'Avatar');
INSERT INTO "movies" VALUES (3,'Inception');
INSERT INTO "movies" VALUES (4,'Interstellar');
INSERT INTO "movies" VALUES (5,'The Dark Knight');
INSERT INTO "movies" VALUES (6,'Forrest Gump');
INSERT INTO "movies" VALUES (7,'The Matrix');
INSERT INTO "movies" VALUES (8,'Gladiator');
INSERT INTO "movies" VALUES (9,'Joker');
INSERT INTO "movies" VALUES (10,'Avengers Endgeme');
INSERT INTO "numbers" VALUES (1,1,'1001');
INSERT INTO "numbers" VALUES (2,2,'1002');
INSERT INTO "numbers" VALUES (3,3,'1003');
INSERT INTO "numbers" VALUES (4,4,'1004');
INSERT INTO "numbers" VALUES (5,5,'1005');
INSERT INTO "numbers" VALUES (6,6,'1006');
INSERT INTO "numbers" VALUES (7,7,'1007');
INSERT INTO "numbers" VALUES (8,8,'1008');
INSERT INTO "numbers" VALUES (9,9,'1009');
INSERT INTO "numbers" VALUES (10,10,'1010');
INSERT INTO "orders" VALUES (1,1);
INSERT INTO "orders" VALUES (2,2);
INSERT INTO "orders" VALUES (3,3);
INSERT INTO "orders" VALUES (4,1);
INSERT INTO "orders" VALUES (5,5);
INSERT INTO "orders" VALUES (6,2);
INSERT INTO "orders" VALUES (7,7);
INSERT INTO "orders" VALUES (8,3);
INSERT INTO "orders" VALUES (9,9);
INSERT INTO "orders" VALUES (10,4);
INSERT INTO "pages" VALUES (1,'Bosh sahifa');
INSERT INTO "pages" VALUES (2,'Biz haqimizda');
INSERT INTO "pages" VALUES (3,'Xizmatlar');
INSERT INTO "pages" VALUES (4,'Aloqa');
INSERT INTO "pages" VALUES (5,'Yangilikalr');
INSERT INTO "pages" VALUES (6,'Blog');
INSERT INTO "pages" VALUES (7,'Mahsulotlar');
INSERT INTO "pages" VALUES (8,'Savollar(FAQ)');
INSERT INTO "pages" VALUES (9,'Ro`yxatdan o`tish');
INSERT INTO "pages" VALUES (10,'Profil sahifasi');
INSERT INTO "participants" VALUES (1,'Otabek Yoqubov');
INSERT INTO "participants" VALUES (2,'Nigora Abdullaeva');
INSERT INTO "participants" VALUES (3,'Kamron Rasulov');
INSERT INTO "participants" VALUES (4,'Gulbahor Ergasheva');
INSERT INTO "participants" VALUES (5,'Sherzod Negmatov');
INSERT INTO "participants" VALUES (6,'Madina To`xtaeva');
INSERT INTO "participants" VALUES (7,'Azizbek Jo`rayev');
INSERT INTO "participants" VALUES (8,'Dilshod Qodirov');
INSERT INTO "participants" VALUES (9,'Feruza Xasanova');
INSERT INTO "participants" VALUES (10,'Umidjon Sattarov');
INSERT INTO "patients" VALUES (1,'Otabek Yoqubov');
INSERT INTO "patients" VALUES (2,'Nigora Abduvaliyeva');
INSERT INTO "patients" VALUES (3,'Kamron Rasulov');
INSERT INTO "patients" VALUES (4,'Gulbahor Ergasheva');
INSERT INTO "patients" VALUES (5,'Sherzod Negmatov ');
INSERT INTO "patients" VALUES (6,'Madina To`xtaeva');
INSERT INTO "patients" VALUES (7,'Azizbek Jo`rayev');
INSERT INTO "patients" VALUES (8,'    Dilshod Qodirov');
INSERT INTO "patients" VALUES (9,'Feruza Xasanova');
INSERT INTO "patients" VALUES (10,'Umid Sattarov');
INSERT INTO "plates" VALUES (1,1,'01A123AA');
INSERT INTO "plates" VALUES (2,2,'01B234BB');
INSERT INTO "plates" VALUES (3,3,'01C345CC');
INSERT INTO "plates" VALUES (4,4,'01D456DD');
INSERT INTO "plates" VALUES (5,5,'01E567EE');
INSERT INTO "plates" VALUES (6,6,'01F678FF');
INSERT INTO "plates" VALUES (7,7,'01G789GG');
INSERT INTO "plates" VALUES (8,8,'01H890HH');
INSERT INTO "plates" VALUES (9,9,'01J901JJ');
INSERT INTO "plates" VALUES (10,10,'01K012KK');
INSERT INTO "playlists" VALUES (1,'Top Hits');
INSERT INTO "playlists" VALUES (2,'Chill Music');
INSERT INTO "playlists" VALUES (3,'Workout Mix');
INSERT INTO "playlists" VALUES (4,'Romantic Songs');
INSERT INTO "playlists" VALUES (5,'Partiy Tim');
INSERT INTO "playlists" VALUES (6,'Uzbek Hits');
INSERT INTO "playlists" VALUES (7,'Classic Music');
INSERT INTO "playlists" VALUES (8,'Rap & Hip-Hop');
INSERT INTO "playlists" VALUES (9,'Jazz Collection');
INSERT INTO "playlists" VALUES (10,'Relaxing Sounds');
INSERT INTO "posts" VALUES (1,1);
INSERT INTO "posts" VALUES (2,2);
INSERT INTO "posts" VALUES (3,3);
INSERT INTO "posts" VALUES (4,1);
INSERT INTO "posts" VALUES (5,5);
INSERT INTO "posts" VALUES (6,2);
INSERT INTO "posts" VALUES (7,7);
INSERT INTO "posts" VALUES (8,3);
INSERT INTO "posts" VALUES (9,9);
INSERT INTO "posts" VALUES (10,4);
INSERT INTO "products" VALUES (1,'Olma');
INSERT INTO "products" VALUES (2,'Banan');
INSERT INTO "products" VALUES (3,'Nok');
INSERT INTO "products" VALUES (4,'Uzum');
INSERT INTO "products" VALUES (5,'Anor');
INSERT INTO "products" VALUES (6,'Shaftoli');
INSERT INTO "products" VALUES (7,'Gilos');
INSERT INTO "products" VALUES (8,'Qulpinay');
INSERT INTO "products" VALUES (9,'Tarvuz');
INSERT INTO "products" VALUES (10,'Qovun');
INSERT INTO "regions" VALUES (1,'Europe');
INSERT INTO "regions" VALUES (2,'Americas');
INSERT INTO "regions" VALUES (3,'Asia');
INSERT INTO "regions" VALUES (4,'Middle East and Africa');
INSERT INTO "sessions" VALUES (1,'Python Basics');
INSERT INTO "sessions" VALUES (2,'SQL Fundamentals');
INSERT INTO "sessions" VALUES (3,'Web Development');
INSERT INTO "sessions" VALUES (4,'Data Science Intro');
INSERT INTO "sessions" VALUES (5,'Machine Learning');
INSERT INTO "sessions" VALUES (6,'Frontend Devlopment');
INSERT INTO "sessions" VALUES (7,'Backend Development');
INSERT INTO "sessions" VALUES (8,'Database Desing ');
INSERT INTO "sessions" VALUES (9,'API Development');
INSERT INTO "sessions" VALUES (10,'Cyber Security');
INSERT INTO "students" VALUES (1,'Otabek Yoqubov');
INSERT INTO "students" VALUES (2,'Nigora Abdullayeva');
INSERT INTO "students" VALUES (3,'Kamron Rasulov');
INSERT INTO "students" VALUES (4,'Gulbahor Ergasheva');
INSERT INTO "students" VALUES (5,'Sherzod Negmatov');
INSERT INTO "students" VALUES (6,'Madina To`xtaeva');
INSERT INTO "students" VALUES (7,'Azizbek Jo`raev');
INSERT INTO "students" VALUES (8,'Dilshod Qodirov');
INSERT INTO "students" VALUES (9,'Feruza Xasanova');
INSERT INTO "students" VALUES (10,'Umidjon Sattarov');
INSERT INTO "tasks" VALUES (1,1);
INSERT INTO "tasks" VALUES (2,2);
INSERT INTO "tasks" VALUES (3,3);
INSERT INTO "tasks" VALUES (4,1);
INSERT INTO "tasks" VALUES (5,5);
INSERT INTO "tasks" VALUES (6,2);
INSERT INTO "tasks" VALUES (7,7);
INSERT INTO "tasks" VALUES (8,3);
INSERT INTO "tasks" VALUES (9,9);
INSERT INTO "tasks" VALUES (10,4);
INSERT INTO "urls" VALUES (1,1,'https://site.uz/hpme');
INSERT INTO "urls" VALUES (2,2,'https://site.uz/about');
INSERT INTO "urls" VALUES (3,3,'https://site.uz/services');
INSERT INTO "urls" VALUES (4,4,'https://site.uz/contact');
INSERT INTO "urls" VALUES (5,5,'https://site.uz/news');
INSERT INTO "urls" VALUES (6,6,'https://site.uz/blog');
INSERT INTO "urls" VALUES (7,7,'https://site.uz/products');
INSERT INTO "urls" VALUES (8,8,'https://site.uz/faq');
INSERT INTO "urls" VALUES (9,9,'https://site.uz/register');
INSERT INTO "urls" VALUES (10,10,'https://site.uz/profile');
INSERT INTO "users" VALUES (1,'Ali Valiyev');
INSERT INTO "users" VALUES (2,'Dilshod Karimov');
INSERT INTO "users" VALUES (3,'Malika Tursunova');
INSERT INTO "users" VALUES (4,'Jasur Raxmonov');
INSERT INTO "users" VALUES (5,'Zarina Qodirova ');
INSERT INTO "users" VALUES (6,'Bekzod Islomov ');
INSERT INTO "users" VALUES (7,'Shahnoza Abdullayeva');
INSERT INTO "users" VALUES (8,'Oybek Xasanov ');
INSERT INTO "users" VALUES (9,'Nigora Ergasheva ');
INSERT INTO "users" VALUES (10,'Sardor Yo`ldoshev');
COMMIT;
