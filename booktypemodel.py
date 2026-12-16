# 图书类别实体类
class BookType:
    # 编号 主键id
    id = None
    # 图书类别名称
    bookTypeName = None
    # 图书类别描述
    bookTypeDesc = None

    def __init__(self, bookTypeName, bookTypeDesc):
        self.bookTypeDesc = bookTypeDesc
        self.bookTypeName = bookTypeName

    # 重载构造方法 三个属性的构造 无需实例化即可调用
    @staticmethod
    def my_constructor(id, bookTypeName, bookTypeDesc):
        obj = BookType(bookTypeName, bookTypeDesc)
        obj.id = id
        return obj
