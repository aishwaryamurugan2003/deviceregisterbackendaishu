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
  `ts` BIGINT DEFAULT 0 PRIMARY KEY,
  `sensor_group` varchar(255),
  `device` varchar(255),
  `id` varchar(255),
  `brand` integer
);

CREATE TABLE `sensor_brands` (
  `id` varchar(255) PRIMARY KEY,
  `label` varchar(255),
  `ts`  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`device`) REFERENCES `device` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`device_group`) REFERENCES `device_group` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`device`) REFERENCES `device` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`wifi`) REFERENCES `wifi` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`sensor_group`) REFERENCES `sensor_groups` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`brand`) REFERENCES `sensor_brands` (`id`);
