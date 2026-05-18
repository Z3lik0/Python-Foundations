class Data:
    def __init__(self, obj_list:list):
        self.data = obj_list
    
    def compute(self, f1, f2):
        return (f1(self.data), f2(self.data))