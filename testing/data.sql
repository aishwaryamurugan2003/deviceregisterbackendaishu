CREATE TABLE `device` (
  `id` varchar(255) PRIMARY KEY,
  `mac_address` varchar(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE `device_group` (
  `id` varchar(255) PRIMARY KEY,
  `name` varchar(255),
  `status` boolean,
  `server` varchar(255),
  `mqtt_topic` varchar(255),
  `db` varchar(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE `node_server` (
  `id` varchar(255) PRIMARY KEY,
  `server` varchar(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE `wifi` (
  `id` integer AUTO_INCREMENT PRIMARY KEY,
  `ssid` varchar(255),
  `password` varchar(255)
);

CREATE TABLE `fact_device_group` (
  `id` integer AUTO_INCREMENT PRIMARY KEY,
  `device_group` varchar(255),
  `device` varchar(255),
  `wifi` integer(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE `sensor_groups` (
  `id` varchar(255) PRIMARY KEY,
  `label` varchar(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE `sensor_details` (
  `ts` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `sensor_group` varchar(255),
  `device` varchar(255),
  `sensor_id` varchar(255),
  `id` integer AUTO_INCREMENT PRIMARY KEY,
  `brand` varchar(255)
);

CREATE TABLE `sensor_brands` (
  `id` varchar(255) PRIMARY KEY,
  `label` varchar(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE `device_group` ADD FOREIGN KEY (`server`) REFERENCES `node_server` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`device`) REFERENCES `device` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`device_group`) REFERENCES `device_group` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`device`) REFERENCES `device` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`wifi`) REFERENCES `wifi` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`sensor_group`) REFERENCES `sensor_groups` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`brand`) REFERENCES `sensor_brands` (`id`);

insert into sensor_groups (id, label) values
('ACC','Accelerometer'),
('GPS','Gyroscope'),
('SUN','Sunlight'),
('ADP','ADP'),
('ANT','ANT'),
('DBT','DBT'),
('DON','Dongle'),
('FAN','Fan'),
('PMD','PM_DF_Robot'),
('PMS','PM_SEN_55'),
('PWR','Power_Module'),
('UPS','UPS'),
('SNMG','Mobile_Board'),
('SNSG','Stationary_Board'),
('SNLG','Left_Mirror_Board');

insert into device  (id) value ('SG1');
insert into device  (id) value ('SG2');
insert into device  (id) value ('SG3');
insert into device  (id) value ('SG4');
insert into device  (id) value ('SG5');
insert into device  (id) value ('SG7');
insert into device  (id) value ('SG6');
insert into device  (id) value ('SG8');
insert into device  (id) value ('SG9');
insert into device  (id) value ('SG10');
insert into device  (id) value ('SG11');
insert into device  (id) value ('SG12');
insert into device  (id) value ('SG13');
insert into device  (id) value ('SG14');
insert into device  (id) value ('SG15');
insert into device  (id) value ('SG16');
insert into device  (id) value ('SG17');
insert into device  (id) value ('SG18');
insert into device  (id) value ('SG19');
insert into device  (id) value ('SG20');
insert into device  (id) value ('SG21');
insert into device  (id) value ('SG22');
insert into device  (id) value ('SG23');
insert into device  (id) value ('SG24');
insert into device  (id) value ('SG25');
insert into device  (id) value ('SG26');
insert into device  (id) value ('SG27');
insert into device  (id) value ('SG28');
insert into device  (id) value ('SG29');
insert into device  (id) value ('SG30');
insert into device  (id) value ('SG31');
insert into device  (id) value ('SG32');
insert into device  (id) value ('SG33');
insert into device  (id) value ('SG34');
insert into device  (id) value ('SG35');
insert into device  (id) value ('SG36');
insert into device  (id) value ('SG37');
insert into device  (id) value ('SG38');
insert into device  (id) value ('SG39');
insert into device  (id) value ('SG40');
insert into device  (id) value ('SG41');
insert into device  (id) value ('SG42');
insert into device  (id) value ('SG43');
insert into device  (id) value ('SG44');
insert into device  (id) value ('SG45');
insert into device  (id) value ('SG46');
insert into device  (id) value ('SG47');
insert into device  (id) value ('SG48');
insert into device  (id) value ('SG49');
insert into device  (id) value ('SG50');
insert into device  (id) value ('SG51');
insert into device  (id) value ('SG52');
insert into device  (id) value ('SG53');
insert into device  (id) value ('SG54');
insert into device  (id) value ('SG55');
insert into device  (id) value ('SG56');
insert into device  (id) value ('SG57');
insert into device  (id) value ('SG58');
insert into device  (id) value ('SG59');
insert into device  (id) value ('SG60');
insert into device  (id) value ('SG61');
insert into device  (id) value ('SG62');
insert into device  (id) value ('SG63');
insert into device  (id) value ('SG64');
insert into device  (id) value ('SG65');
insert into device  (id) value ('SG66');
insert into device  (id) value ('SG67');
insert into device  (id) value ('SG68');
insert into device  (id) value ('SG69');
insert into device  (id) value ('SG70');
insert into device  (id) value ('SG71');
insert into device  (id) value ('SG72');
insert into device  (id) value ('SG73');
insert into device  (id) value ('SG74');
insert into device  (id) value ('SG75');
insert into device  (id) value ('SG76');
insert into device  (id) value ('SG77');
insert into device  (id) value ('SG78');
insert into device  (id) value ('SG79');
insert into device  (id) value ('SG80');
insert into device  (id) value ('SG81');
insert into device  (id) value ('SG82');
insert into device  (id) value ('SG83');
insert into device  (id) value ('SG84');
insert into device  (id) value ('SG85');
insert into device  (id) value ('SG86');
insert into device  (id) value ('SG87');
insert into device  (id) value ('SG88');
insert into device  (id) value ('SG89');
insert into device  (id) value ('SG90');
insert into device  (id) value ('SG91');
insert into device  (id) value ('SG92');
insert into device  (id) value ('SG93');
insert into device  (id) value ('SG94');
insert into device  (id) value ('SG95');
insert into device  (id) value ('SG96');
insert into device  (id) value ('SG97');
insert into device  (id) value ('SG98');
insert into device  (id) value ('SG99');
insert into device  (id) value ('SG100');
insert into device  (id) value ('SG101');
insert into device  (id) value ('SG102');
insert into device  (id) value ('SG103');
insert into device  (id) value ('SG104');
insert into device  (id) value ('SG105');

insert into device  (id) value ('MG1');
insert into device  (id) value ('MG2');
insert into device  (id) value ('MG3');
insert into device  (id) value ('MG4');
insert into device  (id) value ('MG5');
insert into device  (id) value ('MG6');
insert into device  (id) value ('MG7');
insert into device  (id) value ('MG8');
insert into device  (id) value ('MG9');
insert into device  (id) value ('MG10');
insert into device  (id) value ('MG11');
insert into device  (id) value ('MG12');
insert into device  (id) value ('MG13');
insert into device  (id) value ('MG14');
insert into device  (id) value ('MG15');
insert into device  (id) value ('MG16');
insert into device  (id) value ('MG17');
insert into device  (id) value ('MG18');
insert into device  (id) value ('MG19');
insert into device  (id) value ('MG20');
insert into device  (id) value ('MG21');
insert into device  (id) value ('MG22');
insert into device  (id) value ('MG23');
insert into device  (id) value ('MG24');
insert into device  (id) value ('MG25');
insert into device  (id) value ('MG26');
insert into device  (id) value ('MG27');
insert into device  (id) value ('MG28');
insert into device  (id) value ('MG29');
insert into device  (id) value ('MG30');
insert into device  (id) value ('MG31');
insert into device  (id) value ('MG32');
insert into device  (id) value ('MG33');
insert into device  (id) value ('MG34');
insert into device  (id) value ('MG35');
insert into device  (id) value ('MG36');
insert into device  (id) value ('MG37');
insert into device  (id) value ('MG38');
insert into device  (id) value ('MG39');
insert into device  (id) value ('MG40');
insert into device  (id) value ('MG41');
insert into device  (id) value ('MG42');
insert into device  (id) value ('MG43');
insert into device  (id) value ('MG44');
insert into device  (id) value ('MG45');
insert into device  (id) value ('MG46');
insert into device  (id) value ('MG47');
insert into device  (id) value ('MG48');
insert into device  (id) value ('MG49');
insert into device  (id) value ('MG50');
insert into device  (id) value ('MG51');
insert into device  (id) value ('MG52');
insert into device  (id) value ('MG53');
insert into device  (id) value ('MG54');
insert into device  (id) value ('MG55');
insert into device  (id) value ('MG56');
insert into device  (id) value ('MG57');
insert into device  (id) value ('MG58');
insert into device  (id) value ('MG59');
insert into device  (id) value ('MG60');
insert into device  (id) value ('MG61');
insert into device  (id) value ('MG62');
insert into device  (id) value ('MG63');
insert into device  (id) value ('MG64');
insert into device  (id) value ('MG65');
insert into device  (id) value ('MG66');
insert into device  (id) value ('MG67');
insert into device  (id) value ('MG68');
insert into device  (id) value ('MG69');
insert into device  (id) value ('MG70');

insert into device  (id) value ('LMG1');
insert into device  (id) value ('LMG2');
insert into device  (id) value ('LMG3');
insert into device  (id) value ('LMG4');
insert into device  (id) value ('LMG5');
insert into device  (id) value ('LMG6');
insert into device  (id) value ('LMG7');
insert into device  (id) value ('LMG8');
insert into device  (id) value ('LMG9');
insert into device  (id) value ('LMG10');
insert into device  (id) value ('LMG11');
insert into device  (id) value ('LMG12');
insert into device  (id) value ('LMG13');
insert into device  (id) value ('LMG14');
insert into device  (id) value ('LMG15');
insert into device  (id) value ('LMG16');
insert into device  (id) value ('LMG17');
insert into device  (id) value ('LMG18');
insert into device  (id) value ('LMG19');
insert into device  (id) value ('LMG20');
insert into device  (id) value ('LMG21');
insert into device  (id) value ('LMG22');
insert into device  (id) value ('LMG23');
insert into device  (id) value ('LMG24');
insert into device  (id) value ('LMG25');
insert into device  (id) value ('LMG26');
insert into device  (id) value ('LMG27');
insert into device  (id) value ('LMG28');
insert into device  (id) value ('LMG29');
insert into device  (id) value ('LMG30');
insert into device  (id) value ('LMG31');
insert into device  (id) value ('LMG32');
insert into device  (id) value ('LMG33');
insert into device  (id) value ('LMG34');
insert into device  (id) value ('LMG35');
insert into device  (id) value ('LMG36');
insert into device  (id) value ('LMG37');
insert into device  (id) value ('LMG38');
insert into device  (id) value ('LMG39');
insert into device  (id) value ('LMG40');
insert into device  (id) value ('LMG41');
insert into device  (id) value ('LMG42');
insert into device  (id) value ('LMG43');
insert into device  (id) value ('LMG44');
insert into device  (id) value ('LMG45');

insert into node_server (id,server) values ('NULL','NULL');;

INSERT INTO wifi (id,ssid,password) values (1,'NULL','NULL');;

INSERT INTO `device_group` (id, name , status, server, mqtt_topic, db) VALUES ('NULL','NULL',1,"NULL","NULL","NULL");;

INSERT INTO node_server (id, server) values ('NR1','collocationstudy.kaatru.org');

INSERT INTO `device_group` (id, name , status, server, mqtt_topic, db) VALUES ('GURUGRAM','Gurugram Devices',1,"NR1","coloc4/+/sen","admin");;



INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG1','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG2','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG3','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG4','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG5','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG6','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG7','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG8','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG9','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG10','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG11','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG12','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG13','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG14','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG15','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG16','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG17','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG18','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG19','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG20','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG21','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG22','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG23','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG24','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG25','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG26','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG27','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG28','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG29','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG30','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG31','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG32','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG33','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG34','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG35','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG36','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG37','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG38','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG39','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG40','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG41','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG42','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG43','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG44','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG45','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG46','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG47','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG48','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG49','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG50','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG51','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG52','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG53','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG54','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG55','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG56','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG57','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG58','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG59','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG60','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG61','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG62','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG63','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG64','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG65','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG66','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG67','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG68','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG69','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG70','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG71','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG72','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG73','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG74','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG75','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG76','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG77','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG78','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG79','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG80','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG81','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG82','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG83','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG84','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG85','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG86','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG87','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG88','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG89','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG90','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG91','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG92','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG93','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG94','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG95','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG96','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG97','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG98','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG99','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG100','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG101','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG102','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG103','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG104','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'SG105','GURUGRAM');

INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG1','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG2','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG3','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG4','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG5','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG6','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG7','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG8','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG9','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG10','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG11','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG12','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG13','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG14','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG15','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG16','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG17','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG18','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG19','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG20','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG21','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG22','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG23','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG24','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG25','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG26','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG27','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG28','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG29','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG30','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG31','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG32','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG33','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG34','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG35','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG36','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG37','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG38','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG39','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG40','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG41','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG42','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG43','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG44','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG45','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG46','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG47','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG48','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG49','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG50','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG51','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG52','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG53','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG54','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG55','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG56','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG57','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG58','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG59','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG60','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG61','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG62','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG63','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG64','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG65','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG66','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG67','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG68','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG69','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'MG70','GURUGRAM');

INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG1','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG2','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG3','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG4','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG5','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG6','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG7','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG8','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG9','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG10','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG11','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG12','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG13','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG14','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG15','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG16','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG17','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG18','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG19','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG20','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG21','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG22','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG23','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG24','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG25','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG26','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG27','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG28','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG29','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG30','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG31','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG32','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG33','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG34','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG35','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG36','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG37','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG38','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG39','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG40','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG41','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG42','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG43','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG44','GURUGRAM');
INSERT INTO fact_device_group (wifi,device,device_group) VALUES (1,'LMG45','GURUGRAM');















