CREATE DATABASE IF NOT EXISTS logs_db;
USE logs_db;

CREATE TABLE IF NOT EXISTS logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ip VARCHAR(45),
    date_log VARCHAR(20),
    heure VARCHAR(20),
    methode VARCHAR(10),
    requete VARCHAR(255),
    code_http INT,
    taille VARCHAR(20),
    client_http VARCHAR(100)
);
