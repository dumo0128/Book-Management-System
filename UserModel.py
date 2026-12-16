# 创建用户实体类
class User:
    # 编号 主键ID
    id = None
    # 用户名
    userName = " "
    # 密码
    password = " "
    # 新密码
    newpassword = " "

    def __init__(self, userName, password):
        self.userName = userName
        self.password = password

    #静态构造函数 无需实例化即可调用
    @staticmethod
    def my_constructor(userName, password, newpassword):
        obj = User(userName, password)
        obj.newpassword = newpassword
        return obj
