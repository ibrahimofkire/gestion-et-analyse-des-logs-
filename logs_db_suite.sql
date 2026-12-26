USE logs_db;
SET NAMES utf8mb4;
SET SQL_SAFE_UPDATES = 0;

CREATE TABLE IF NOT EXISTS alertes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ip VARCHAR(45),
    message VARCHAR(255),
    date_alerte DATETIME
);
TRUNCATE TABLE alertes;
DROP TRIGGER IF EXISTS verifier_code;
DROP TRIGGER IF EXISTS alerte_sensible;

-- 3 Consultation
SELECT COUNT(*) AS total FROM logs;
SELECT code_http, COUNT(*) AS total FROM logs GROUP BY code_http ORDER BY total DESC;
SELECT ip, COUNT(*) AS total FROM logs GROUP BY ip ORDER BY total DESC LIMIT 10;

-- 4 Vues
CREATE OR REPLACE VIEW erreurs AS
SELECT id, ip, date_heure, requete, code_http FROM logs
WHERE code_http >= 400
WITH CHECK OPTION;

CREATE OR REPLACE VIEW erreurs_par_ip AS
SELECT ip, COUNT(*) AS nb_erreurs FROM erreurs GROUP BY ip;

SELECT * FROM erreurs_par_ip ORDER BY nb_erreurs DESC LIMIT 5;

-- 5 Transaction annulée (ROLLBACK)
START TRANSACTION;
DELETE FROM logs WHERE code_http = 404;
ROLLBACK;
SELECT COUNT(*) AS total_apres_rollback FROM logs;

-- 6 Fonction
DROP FUNCTION IF EXISTS categorie;
DELIMITER |
CREATE FUNCTION categorie(code INT) RETURNS VARCHAR(20)
DETERMINISTIC
BEGIN
    RETURN CASE
        WHEN code < 300 THEN 'Succès'
        WHEN code < 400 THEN 'Redirection'
        WHEN code < 500 THEN 'Erreur client'
        ELSE 'Erreur serveur'
    END;
END |
DELIMITER ;

SELECT categorie(code_http) AS categorie, COUNT(*) AS total FROM logs GROUP BY categorie(code_http);

-- 7. Déclencheurs
DELIMITER |
-- refuse un code HTTP impossible
CREATE TRIGGER verifier_code BEFORE INSERT ON logs
FOR EACH ROW
BEGIN
    IF NEW.code_http NOT BETWEEN 100 AND 599 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Code HTTP invalide';
    END IF;
END |

-- cree une alerte pour chaque nouvel acces a un fichier sensible
CREATE TRIGGER alerte_sensible AFTER INSERT ON logs
FOR EACH ROW
BEGIN
    IF NEW.requete IN ('/.env', '/wp-login.php', '/admin') THEN
        INSERT INTO alertes (ip, message, date_alerte)
        VALUES (NEW.ip, CONCAT('Accès sensible : ', NEW.requete), NEW.date_heure);
    END IF;
END |
DELIMITER ;

INSERT INTO logs (ip, date_heure, methode, requete, code_http, taille, client_http)
VALUES ('10.0.0.99', NOW(), 'GET', '/.env', 404, 0, 'test');
SELECT * FROM alertes;
DELETE FROM alertes;
DELETE FROM logs WHERE ip = '10.0.0.99';

-- 8. Procédure avec curseur : une alerte par IP ayant trop d'erreurs
DROP PROCEDURE IF EXISTS detecter_ip_suspectes;
DELIMITER |
CREATE PROCEDURE detecter_ip_suspectes(IN seuil INT)
BEGIN
    DECLARE v_ip VARCHAR(45);
    DECLARE v_nb INT;
    DECLARE fini INT DEFAULT 0;
    DECLARE curseur CURSOR FOR
        SELECT ip, nb_erreurs FROM erreurs_par_ip WHERE nb_erreurs >= seuil;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET fini = 1;

    OPEN curseur;
    boucle: LOOP
        FETCH curseur INTO v_ip, v_nb;
        IF fini = 1 THEN
            LEAVE boucle;
        END IF;
        INSERT INTO alertes (ip, message, date_alerte)
        VALUES (v_ip, CONCAT(v_nb, ' erreurs détectées'), NOW());
    END LOOP;
    CLOSE curseur;
END |
DELIMITER ;

CALL detecter_ip_suspectes(20);
SELECT * FROM alertes;

-- 9. Utilisateurs et privilèges (changez les mots de passe)
DROP USER IF EXISTS 'analyste'@'localhost';
DROP USER IF EXISTS 'importateur'@'localhost';
CREATE USER 'analyste'@'localhost' IDENTIFIED BY 'ITIRC';
CREATE USER 'importateur'@'localhost' IDENTIFIED BY 'ITIRC';
GRANT SELECT ON logs_db.* TO 'analyste'@'localhost';
GRANT SELECT, INSERT ON logs_db.logs TO 'importateur'@'localhost';
GRANT UPDATE ON logs_db.logs TO 'analyste'@'localhost';
REVOKE UPDATE ON logs_db.logs FROM 'analyste'@'localhost';
SHOW GRANTS FOR 'analyste'@'localhost';