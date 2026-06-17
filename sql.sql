CREATE DATABASE db_escuela;
USE db_escuela;
CREATE TABLE alumno(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR (100),
    edad INT,
    correo VARCHAR (100),
    telefono INT
);
INSERT INTO alumnos (nombre,edad,correo,telefono) VALUES (
    'Yader Alvarez',
    '19',
    'yader877584@gmail.com',
    '9837007744'
);

SELECT * FROM alumno;