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

-- insert into device (id,mac_address) values ('SGTESTREGISTER','ASDF:34L:AIOQ:239');

insert into node_server (id,server) values ('NULL','NULL');

-- insert into node_server (id,server) values ('NR1','node.kaatru.org');


INSERT INTO `device_group` (id, name , status, server, mqtt_topic, db) VALUES ('NULL','NULL',0,"NULL","NULL","NULL");

-- INSERT INTO `device_group` (id, name , status, server, mqtt_topic, db) VALUES ('GROUP','GURURGRAM',0,"NR1","PROD/CHN/+/SEN","ADMIN");


INSERT INTO wifi (id,ssid,password) values (1,'NULL','NULL');


-- INSERT INTO wifi (ssid , password) values ('SG1','password123#');

