CREATE DATABASE MasterData;

\c MasterData

CREATE TABLE dispositivos(
    id_dispositivos serial primary key,
    nombre varchar(50) not null,
    marca varchar(50) not null,
    tipo varchar(50) not null,
    ip varchar(20) not null,
    estado varchar(50) not null,
    precio Decimal(10,2) not null,
    stock int not null
);

CREATE TABLE cliente(
    id_cliente serial primary key,
    nombre varchar(50) not null,
    apellido varchar(50) not null,
    direccion varchar(50) not null,
    correo varchar(50) unique not null
);

CREATE TABLE vendedor(
    id_vendedor serial primary key,
    nombre varchar(50) not null,
    apellido varchar(50) not null,
    correo varchar(50) unique not null,
    telefono varchar(12) unique not null,
    cargo varchar(50) not null
);

CREATE TABLE ventas(
    id_ventas serial primary key,
    pago_total decimal(10,2) not null,
    fecha date not null,
    id_vendedor int not null,
    id_cliente int not null,
    foreign key (id_vendedor) references vendedor(id_vendedor),
    foreign key(id_cliente) references cliente(id_cliente)
);

CREATE TABLE detalle_venta(
    id_detalle_venta serial primary key,
    cantidad int not null,
    id_dispositivos int not null,
    precio_unitario decimal(10,2),
    subtotal decimal(10,2) not null,
    id_ventas int not null,
    foreign key (id_ventas) references ventas(id_ventas),
    foreign key(id_dispositivos) references dispositivos(id_dispositivos)
);
