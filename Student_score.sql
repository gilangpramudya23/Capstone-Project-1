-- Berikut ini adalah database nilai siswa dengan nama database Student_Score
-- Dalam database ini, kita akan memuat nilai siswa pada kursus sains dari beberapa kelas dan mata pelajaran

DROP DATABASE IF EXISTS Student_Score;
CREATE DATABASE Student_Score;
USE Student_Score;

show tables;

-- Database ini terdiri dari 4 tabel dengan isi berbeda.
-- Tabel 1 berisi data siswa.

CREATE TABLE Student(
	Student_Id	INT NOT NULL,
    First_Name VARCHAR(20) NOT NULL,
    Last_Name VARCHAR(20) NOT NULL,
    Birth_Date DATE NOT NULL,
    Gender ENUM ('M', 'F') NOT NULL,
    Primary Key (Student_Id)
);

-- Tabel 2 menunjukkan kelas-kelas yang diikuti oleh siswa.

CREATE TABLE Class(
	Class_Code CHAR (3) NOT NULL,
    Class_Name VARCHAR(10) NOT NULL,
    Primary Key (Class_Code),
    Unique Key (Class_Name)
);

-- Tabel 3 menampilkan data kelas siswa

CREATE TABLE Student_Class(
    Student_Id INT NOT NULL,
    Class_Code CHAR(3) NOT NULL,
    FOREIGN KEY (Student_Id) REFERENCES Student(Student_Id),
    FOREIGN KEY (Class_Code) REFERENCES Class(Class_Code),
    PRIMARY KEY (Student_Id, Class_Code)
);

-- Tabel 4 menyajikan nilai mata pelajaran setiap siswa di setiap kelas.

CREATE TABLE Subjects_Score(
	Student_Id	INT NOT NULL,
    Math INT NOT NULL,
    Physics INT NOT NULL,
    Chemistry INT NOT NULL,
    Biology INT NOT NULL,
    foreign key (Student_Id) references Student (Student_Id) ON DELETE CASCADE,
    primary key (Student_Id)
);

show tables;

-- Menginput data ke dalam setiap tabel yang telah dibuat.

insert into Student VALUES (1, 'David', 'Williams', '2000-12-20', 'M'),
(2, 'Mary', 'Garcia', '2000-03-01', 'F'),
(3, 'Patricia', 'Miller', '2001-10-09', 'F'),
(4, 'William', 'Hernandez', '2000-01-12', 'M'),
(5, 'Joseph', 'Thompson', '2001-01-02', 'M'),
(6, 'Susan', 'Lopez', '2001-02-24', 'F'),
(7, 'James', 'Anderson', '2000-10-12', 'M'),
(8, 'Charles', 'Moore', '2001-04-30', 'M'),
(9, 'Sarah', 'Clark', '2000-10-02', 'F'),
(10, 'Karen', 'Lewis', '2001-11-07', 'F'),
(11, 'Haruto', 'Tanaka', '2000-12-06', 'M'),
(12, 'Itsuki', 'Kobayashi', '2001-07-01', 'M'),
(13, 'Ren', 'Yamamoto', '2001-08-09', 'M'),
(14, 'Takumi', 'Nakamura', '2000-09-30', 'M'),
(15, 'Daichi', 'Fujimoto', '2001-12-31', 'M'),
(16, 'Aiko', 'Shimizu', '2000-10-02', 'F'),
(17, 'Sakura', 'Kawasaki', '2001-03-02', 'F'),
(18, 'Yume', 'Okada', '2000-05-06', 'F'),
(19, 'Ayaka', 'Kudo', '2001-06-17', 'F'),
(20, 'Misaki', 'Hirano', '2000-07-18', 'F'),
(21, 'Andi', 'Wijaya', '2001-12-04', 'M'),
(22, 'Budi', 'Santoso', '2001-12-04', 'M'),
(23, 'Agus', 'Saputra', '2000-03-16', 'M'),
(24, 'Rizky', 'Kurniawan', '2001-04-06', 'M'),
(25, 'Adi', 'Gunawan', '2001-05-07', 'M'),
(26, 'Dewi', 'Anggraini', '2001-12-01', 'F'),
(27, 'Lina', 'Setiawan', '2000-10-09', 'F'),
(28, 'Rina', 'Wahyudi', '2000-10-03', 'F'),
(29, 'Fitri', 'Handayani', '2001-07-15', 'F'),
(30, 'Ayu', 'Susanto', '2000-09-12', 'F')
;

select * from Student;

-- Masukkan data ke dalam tabel Class

insert into Class VALUE ('USA', 'Amerika'),
('JPN', 'Jepang'),
('INA', 'Indonesia');

select * from Class;

-- Masukkan data ke dalam tabel student_class

insert into Student_Class VALUES (1, 'USA'),
(2, 'USA'),
(3, 'USA'),
(4, 'USA'),
(5, 'USA'),
(6, 'USA'),
(7, 'USA'),
(8, 'USA'),
(9, 'USA'),
(10, 'USA'),
(11, 'JPN'),
(12, 'JPN'),
(13, 'JPN'),
(14, 'JPN'),
(15, 'JPN'),
(16, 'JPN'),
(17, 'JPN'),
(18, 'JPN'),
(19, 'JPN'),
(20, 'JPN'),
(21, 'INA'),
(22, 'INA'),
(23, 'INA'),
(24, 'INA'),
(25, 'INA'),
(26, 'INA'),
(27, 'INA'),
(28, 'INA'),
(29, 'INA'),
(30, 'INA')
;

select * from Student_Class;

-- Masukkan data ke dalam tabel subject_score.

insert into Subjects_Score VALUE (1,80,78,75,90),
(2,90,87,85,70),
(3,90,86,85,75),
(4,80,80,76,90),
(5,78,70,67,86),
(6,69,73,75,85),
(7,80,85,88,90),
(8,65,60,75,80),
(9,70,73,80,81),
(10,75,80,76,90),
(11,86,86,90,80),
(12,65,70,80,85),
(13,67,79,86,90),
(14,70,75,70,80),
(15,85,87,90,85),
(16,80,78,85,80),
(17,78,89,90,86),
(18,60,76,75,78),
(19,80,78,80,86),
(20,87,88,89,90),
(21,76,87,89,90),
(22,87,83,84,81),
(23,65,70,75,70),
(24,69,70,75,80),
(25,70,75,80,88),
(26,78,80,88,90),
(27,90,88,90,89),
(28,75,78,77,77),
(29,80,82,81,85),
(30,80,80,85,85);

select * from Subjects_Score;

-- Mengambil data tertentu dari tabel.
select * from Subjects_Score order by Student_Id;

select * from Subjects_Score where Math < 80;

select Student_Id, Math from Subjects_Score
where Math < 80;

-- Menggabungkan tabel menggunakan LEFT JOIN berdasarkan Student_Id, dengan menggunakan alias.
-- Data ini akan digunakan untuk analisis menggunakan Python

select A.Student_Id, A. First_Name, A.Last_Name, A.Gender,
	B.Class_Code, B.Class_Name,
	C.Math, C.Physics, C.Chemistry, C.Biology
from Student A
left join Student_Class D on A.Student_Id = D.Student_Id
left join Class B on D.Class_Code = B.Class_Code
left join Subjects_Score C on A.Student_Id = C.Student_Id
;
