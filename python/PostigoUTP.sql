CREATE DATABASE PostigoUTP

USE PostigoUTP

create table usuarios 
(
dni varchar (10) not null,
nombre varchar(100) not null,
edad int not null
constraint pk_usuarios primary key (dni)
)

SELECT *
FROM USUARIOS