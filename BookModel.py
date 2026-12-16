"""
图书模块实体类
"""
#图书类
class Book:
    #编号 主键id
    id = None
    #图书名称
    bookName = None
    #图书作者
    author = None
    #作者性别
    sex = '男'
    #图书价格
    price = None
    #图书类别id
    bookTypeId = -1
    #图书类别描述
    bookDesc = None

    def __init__(self, bookName, author, bookTypeId):
        self.bookName = bookName
        self.author = author
        self.bookTypeId = bookTypeId

    # 重载构造方法
    @staticmethod
    def my_constructor(bookName, author, sex, price, bookTypeId, bookDesc):
        obj = Book(bookName, author, bookTypeId)
        obj.bookDesc = bookDesc
        obj.sex = sex
        obj.price = price
        return obj

    # 重载构造方法
    @staticmethod
    def my_constructor2(id, bookName, author, sex, price, bookTypeId, bookDesc):
        obj = Book(bookName, author, bookTypeId)
        obj.id = id
        obj.bookDesc = bookDesc
        obj.sex = sex
        obj.price = price
        return obj
