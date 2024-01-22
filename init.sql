CREATE TABLE `device` (
  `id` varchar(255) PRIMARY KEY,
  `mac_address` varchar(255),
  `ts` TimeStamp
);

CREATE TABLE `group` (
  `id` varchar(255) PRIMARY KEY,
  `name` varchar(255),
  `status` boolean,
  `server` varchar(255),
  `mqtt_topic` varchar(255),
  `db` varchar(255)
);

CREATE TABLE `wifi` (
  `id` varchar(255),
  `ssid` varchar(255),
  `password` varchar(255)
);

CREATE TABLE `brands` (
  `id` integer PRIMARY KEY,
  `label` varchar(255)
);

CREATE TABLE `fact_device_group` (
  `group` integer,
  `device` varchar(255),
  `wifi` varchar(255)
);

CREATE TABLE `sensor_groups` (
  `id` integer PRIMARY KEY,
  `label` varchar(255)
);

CREATE TABLE `sensor_details` (
  `sensor_group` varchar(255),
  `device` varchar(255),
  `sensorid` varchar(255)
);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`device`) REFERENCES `device` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`group`) REFERENCES `group` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`device`) REFERENCES `device` (`id`);

ALTER TABLE `fact_device_group` ADD FOREIGN KEY (`wifi`) REFERENCES `wifi` (`id`);

ALTER TABLE `sensor_details` ADD FOREIGN KEY (`sensor_group`) REFERENCES `sensor_groups` (`id`);
