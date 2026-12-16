-- ============================================================
-- 图书管理系统 数据库初始化脚本
-- 数据库：db_book
-- 使用方法：
--   mysql -u root -p --default-character-set=utf8mb4 < schema.sql
-- 或在 Navicat / DataGrip 等工具中执行本文件
-- ============================================================

CREATE DATABASE IF NOT EXISTS `db_book`
    DEFAULT CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE `db_book`;

SET NAMES utf8mb4;

-- 用户表
CREATE TABLE IF NOT EXISTS `t_user` (
    `id` INT NOT NULL AUTO_INCREMENT COMMENT '用户ID',
    `userName` VARCHAR(20) NOT NULL COMMENT '用户名',
    `password` VARCHAR(20) NOT NULL COMMENT '密码（当前版本为明文存储）',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_user_userName` (`userName`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';

-- 图书类别表
CREATE TABLE IF NOT EXISTS `t_booktype` (
    `id` INT NOT NULL AUTO_INCREMENT COMMENT '类别ID',
    `bookTypeName` VARCHAR(20) NOT NULL COMMENT '类别名称',
    `bookTypeDesc` VARCHAR(1000) DEFAULT NULL COMMENT '类别描述',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='图书类别表';

-- 图书表
CREATE TABLE IF NOT EXISTS `t_book` (
    `id` INT NOT NULL AUTO_INCREMENT COMMENT '图书ID',
    `bookName` VARCHAR(20) NOT NULL COMMENT '图书名称',
    `author` VARCHAR(20) DEFAULT NULL COMMENT '作者',
    `sex` VARCHAR(10) DEFAULT NULL COMMENT '作者性别',
    `price` FLOAT DEFAULT NULL COMMENT '价格',
    `bookTypeId` INT DEFAULT NULL COMMENT '图书类别ID',
    `bookDesc` VARCHAR(1000) DEFAULT NULL COMMENT '图书描述',
    PRIMARY KEY (`id`),
    KEY `idx_book_bookTypeId` (`bookTypeId`),
    CONSTRAINT `fk_book_bookTypeId` FOREIGN KEY (`bookTypeId`) REFERENCES `t_booktype` (`id`)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='图书表';

-- 初始管理员账号（仅在记录不存在时插入）
-- 当前登录逻辑为明文比对，首次登录后请及时修改密码
INSERT IGNORE INTO `t_user` (`id`, `userName`, `password`) VALUES (1, 'admin', '123456');
