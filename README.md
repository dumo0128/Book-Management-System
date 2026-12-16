# Book-Management-System
这是我学习 Python 后完成的第一个完整项目：一个基于 **Python + PyQt6 + MySQL** 的桌面端图书管理系统。
把它上传到 GitHub，用来记录自己的学习过程，也方便之后回顾和继续改进。

## 功能

- **用户登录**：输入用户名和密码进行校验，登录成功后进入主界面，状态栏显示当前登录用户
- **图书管理**
  - 添加图书（书名、作者、价格、类别、描述等）
  - 按书名、作者、图书类别进行模糊查询
  - 选中记录后修改或删除图书信息
- **图书类别管理**
  - 添加、查询、修改、删除图书类别
  - 某个类别下还有图书时不允许删除，避免产生无效的关联数据
- **系统设置**：修改当前用户密码、安全退出

## 技术栈

- Python 3
- PyQt6（界面用 Qt Designer 设计，再用 pyuic6 生成代码，之后手动补充交互逻辑）
- MySQL + PyMySQL
- 简单的分层结构：界面层 / 数据访问层（DAO）/ 实体模型 / 数据库工具

## 目录结构

```
pythonProject/
├── login.py            # 登录界面
├── main.py             # 主界面与菜单导航
├── bookAdd.py          # 添加图书
├── bookmanage.py       # 图书信息管理
├── booktypeadd.py      # 添加图书类别
├── booktypemanager.py  # 图书类别信息管理
├── modifyPassword.py   # 修改密码
├── bookdao.py          # 图书数据访问
├── booktypedao.py      # 图书类别数据访问
├── userdao.py          # 用户数据访问
├── BookModel.py        # 图书实体
├── booktypemodel.py    # 图书类别实体
├── UserModel.py        # 用户实体
├── dbUtil.py           # 数据库连接工具
└── icon/               # 界面图标与背景图
```

## 运行说明

1. 在 MySQL 中创建数据库 `db_book`，包含 `t_user`、`t_book`、`t_booktype` 三张表
2. 安装依赖：`pip install PyQt6 pymysql`
3. 修改 `dbUtil.py` 中的数据库连接信息（主机、端口、账号、密码、库名）
4. 用 PyCharm 打开项目，运行 `login.py` 启动程序

## 学习收获

- 学会用 Qt Designer 设计界面、用 pyuic6 生成代码，并手动绑定按钮和菜单事件
- 理解了数据库连接、游标、事务提交与回滚等基本概念
- 练习了增删改查、模糊查询等 SQL 操作
- 尝试将数据访问代码从界面代码中拆出来，初步体会分层的思想

## 已知不足与后续改进

- SQL 目前通过字符串拼接生成，之后要改成参数化查询，防止 SQL 注入
- 数据库账号和密码直接写在代码里，之后要改成配置文件或环境变量
- 图标和背景图使用了绝对路径，换到别的电脑上可能失效，之后要改成相对路径
- 密码目前是明文存储，之后可以尝试加盐哈希
- 补充建表 SQL 文件、`requirements.txt`、`.gitignore`，让项目更方便运行
- 统一模块导入方式，让项目能在不同环境下直接通过命令行运行
