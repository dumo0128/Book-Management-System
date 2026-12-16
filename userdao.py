# 用户模块-数据访问对象
from UserModel import User
import dbUtil

# 记录当前用户
currentUser: User = None


def login(user: User):
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor() #连接数据库并创建游标
        # 去数据库寻找数据 对应的用户名和密码
        cursor.execute(
            "select * from t_user where userName = %s and password = %s",
            (user.userName, user.password),
        )
        # 执行cursor.fetchone游标会向后移动一行
        # 找到了的话返回一个元组,没找到返回None
        return cursor.fetchone()
    except Exception as e:
        print(e)
    finally:
        dbUtil.closeCon(con)


def modifyPassword(user: User):
    """
    修改密码 用户实体
    """
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute(
            "update t_user set password = %s where userName = %s",
            (user.newpassword, user.userName),
        )
        return cursor.rowcount
    except Exception as e:
        con.rollback() # 回滚所有未提交的操作
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)

