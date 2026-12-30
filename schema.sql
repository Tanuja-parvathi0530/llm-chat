CREATE DATABASE IF NOT EXISTS llmchat_db;
USE llmchat_db;

CREATE TABLE users (
    id           BIGINT AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(50)  NOT NULL,
    mobile       VARCHAR(15)  NOT NULL UNIQUE,
    email        VARCHAR(100) NOT NULL UNIQUE,
    password     VARCHAR(500) NOT NULL,
    status       ENUM('Active','Inactive') NOT NULL DEFAULT 'Active',
    create_date  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE history (
    h_id         BIGINT AUTO_INCREMENT PRIMARY KEY,
    question     TEXT NOT NULL,
    llm_response LONGTEXT,
    create_date  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    status       ENUM('Active','Inactive') NOT NULL DEFAULT 'Active',
    user_id      BIGINT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
