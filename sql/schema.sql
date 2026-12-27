CREATE DATABASE IF NOT EXISTS predicted_outputs;
USE predicted_outputs;

CREATE TABLE IF NOT EXISTS predicted_outputs (
    reason_1               TINYINT NOT NULL,
    reason_2               TINYINT NOT NULL,
    reason_3               TINYINT NOT NULL,
    reason_4               TINYINT NOT NULL,
    month_value            INT NOT NULL,
    transportation_expense INT NOT NULL,
    age                    INT NOT NULL,
    body_mass_index        INT NOT NULL,
    education              TINYINT NOT NULL,
    children               INT NOT NULL,
    pet                    INT NOT NULL,
    probability            FLOAT NOT NULL,
    prediction             TINYINT NOT NULL
);
