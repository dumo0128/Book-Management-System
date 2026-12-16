# 图书管理系统（Book Management System）

这是我大一下学完 Python 后完成的第一个完整项目，也是我 Python 学习过程的一个记录。

项目基于 **Python + PyQt6 + MySQL**，做了一个桌面端的图书管理系统，用来练习 GUI 编程、数据库操作和项目的基本组织方式。

## 已实现的功能

- 用户登录
- 图书添加、按条件查询、修改、删除
- 图书类别添加、查询、修改、删除（类别下还有图书时不能删除）
- 系统设置：修改密码（还在完善中）、安全退出

登录账号保存在数据库的 `t_user` 表中，程序暂时没有注册界面。

## 用到的技术

- Python 3.8
- PyQt6（用 Qt Designer 设计界面，再由 `pyuic6` 生成代码并在其基础上修改）
- MySQL + PyMySQL
- 简单的分层：界面层 / DAO 层 / 实体类 / 数据库和路径工具
- SQL 使用参数化查询
- 数据库配置放在本地 `.env` 文件中，用标准库自行读取
- 图标路径相对于项目目录计算

## 项目结构

```text
login.py / main.py                  # 登录界面与主界面
bookAdd.py / bookmanage.py          # 图书添加与图书管理
booktypeadd.py / booktypemanager.py # 图书类别添加与管理
*dao.py / *Model.py                 # 数据访问与实体类
dbUtil.py / pathUtil.py             # 数据库连接与路径工具
icon/                               # 界面图片
learning/pyqt/                      # 学习过程中的界面练习
schema.sql / requirements.txt / .env.example
```

## 运行方式

1. 执行 `schema.sql` 初始化数据库（默认账号 `admin / 123456`）
2. 复制 `.env.example` 为 `.env`，填写本机 MySQL 连接信息
3. 执行 `python -m pip install -r requirements.txt`
4. 在项目根目录执行 `python login.py`

运行前需要自行安装 Python 和 MySQL。

## 学习收获

- 学会了使用 Qt Designer 和 PyQt6 制作界面并绑定事件
- 复习了 MySQL 的增删改查、模糊查询和表关联
- 尝试把数据访问代码放到独立的 DAO 文件中
- 学习了 Git 和 GitHub 的基本使用
- 逐渐了解了参数化 SQL、相对路径和配置分离等做法

## 后续计划

- 完善修改密码功能和输入校验
- 改进密码的存储方式
- 继续补充界面练习和学习笔记

## 学习记录

学习过程中做的界面练习保存在 [learning/pyqt](learning/pyqt) 目录中，不参与主程序运行，说明见 [learning/README.md](learning/README.md)。
