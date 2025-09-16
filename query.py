# 参数化建模（计算结果查询）
import tkinter
from tkinter import ttk
import tkinter.messagebox
import os

# 还需要在img文件夹中输入对应图片，命名格式1/2/3/4.{id}.1/2.png


class DictData:
    """存储不同框架下的参数选项字典。

    该类包含四个类属性，每个属性都是一个字典，字典的键是参数名称，
    值是该参数可能的取值元组。

    Attributes:
        rh_dict (dict): 增压泵滑油端参数选项。
            包含键：压力、转速、织构、节流环间隙、喷淋管径、喷淋角度、喷淋管数。
        rr_dict (dict): 增压泵燃油端参数选项。
            包含键：压力、转速、织构、出口直径。
        jh_dict (dict): 加力泵滑油端参数选项。
            包含键：转速、压力、入口管径、织构、喷淋角度。
        jr_dict (dict): 加力泵燃油端参数选项。
            包含键：转速、流速、织构、进口管径。
    """
    
    rh_dict = {'压力':('0.1MPa', '0.3MPa', '0.5MPa'),
            '转速':('6630rpm', '8565rpm', '9210rpm'),
            '织构':('无织构', '激光脸'),
            '节流环间隙':('无节流环', '0.1mm', '0.2mm', '0.3mm'),
            '喷淋管径':('0.5mm', '0.6mm', '0.7mm'),
            '喷淋角度':('38°', '35°', '41°'),
            '喷淋管数':('1', '2')}
    rr_dict = {'压力':('0.1MPa', '0.2MPa', '0.3MPa'),
            '转速':('6630rpm', '8565rpm', '9210rpm'),
            '织构':('无织构', '人字槽', '螺旋槽'),
            '出口直径':('2mm', '3mm')}
    jh_dict = {'转速':('18835rpm', '21255rpm', '22600rpm', '23950rpm', '25560rpm', '26906rpm'),
            '压力':('0.25MPa', '0.3MPa', '0.35MPa'),
            '入口管径':('0.7mm', '0.8mm'),
            '织构':('无织构', '激光脸(改)'),
            '喷淋角度':('14.5°', '11.5°', '17.5°')}
    jr_dict = {'转速':('18835rpm', '21255rpm', '22600rpm', '23950rpm', '25560rpm', '26906rpm'),
            '流速':('41.4m/s', '49.89m/s'),
            '织构':('无织构', '新槽型'),
            '进口管径':('1mm', '1.5mm')}

    @classmethod
    def index_for_get(cls, frame_index):
        """根据框架索引获取对应的参数字典。

        Args:
            frame_index (int): 框架索引，取值范围为0-3。
                0: 增压泵滑油端
                1: 增压泵燃油端
                2: 加力泵滑油端
                3: 加力泵燃油端

        Returns:
            dict: 对应框架的参数选项字典。

        Raises:
            ValueError: 当输入的框架索引不在有效范围内时抛出。
        """
        if frame_index == 0:
            return cls.rh_dict
        elif frame_index == 1:
            return cls.rr_dict
        elif frame_index == 2:
            return cls.jh_dict
        elif frame_index == 3:
            return cls.jr_dict
        else:
            raise ValueError("Invalid frame index")

class ExperimentData:
    """存储不同实验条件下的实验数据标识符。

    该类包含四个类属性，每个属性都是一个字典，字典的键是参数组合的元组，
    值是对应的实验数据标识符(ID)。

    Attributes:
        rhdata (dict): 增压泵滑油端实验数据映射。
            键的元组顺序: (压力, 转速, 织构, 节流环间隙, 喷淋管径, 喷淋角度, 喷淋管数)
            值: 实验数据标识符(ID)
        rrdata (dict): 增压泵燃油端实验数据映射。
            键的元组顺序: (压力, 转速, 织构, 出口直径)
            值: 实验数据标识符(ID)
        jhdata (dict): 加力泵滑油端实验数据映射。
            键的元组顺序: (转速, 压力, 入口管径, 织构, 喷淋角度)
            值: 实验数据标识符(ID)
        jrdata (dict): 加力泵燃油端实验数据映射。
            键的元组顺序: (转速, 流速, 织构, 进口管径)
            值: 实验数据标识符(ID)
    """
    rhdata = {
        ('0.1MPa', '6630rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):1,
        ('0.1MPa', '8565rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):2,
        ('0.1MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):3,
        ('0.3MPa', '6630rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):4,
        ('0.3MPa', '8565rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):5,
        ('0.3MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):6,
        ('0.5MPa', '6630rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):7,
        ('0.5MPa', '8565rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):8,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):9,
        ('0.1MPa', '6630rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):10,
        ('0.1MPa', '8565rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):11,
        ('0.1MPa', '9210rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):12,
        ('0.3MPa', '6630rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):13,
        ('0.3MPa', '8565rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):14,
        ('0.3MPa', '9210rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):15,
        ('0.5MPa', '6630rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):16,
        ('0.5MPa', '8565rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):17,
        ('0.5MPa', '9210rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):18,
        ('0.1MPa', '6630rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):19,
        ('0.1MPa', '8565rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):20,
        ('0.1MPa', '9210rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):21,
        ('0.3MPa', '6630rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):22,
        ('0.3MPa', '8565rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):23,
        ('0.3MPa', '9210rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):24,
        ('0.5MPa', '6630rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):25,
        ('0.5MPa', '8565rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):26,
        ('0.5MPa', '9210rpm', '无织构', '0.1mm', '0.5mm', '38°', '1'):27,
        ('0.1MPa', '6630rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):28,
        ('0.1MPa', '8565rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):29,
        ('0.1MPa', '9210rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):30,
        ('0.3MPa', '6630rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):31,
        ('0.3MPa', '8565rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):32,
        ('0.3MPa', '9210rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):33,
        ('0.5MPa', '6630rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):34,
        ('0.5MPa', '8565rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):35,
        ('0.5MPa', '9210rpm', '无织构', '0.2mm', '0.5mm', '38°', '1'):36,
        ('0.1MPa', '6630rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):37,
        ('0.1MPa', '8565rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):38,
        ('0.1MPa', '9210rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):39,
        ('0.3MPa', '6630rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):40,
        ('0.3MPa', '8565rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):41,
        ('0.3MPa', '9210rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):42,
        ('0.5MPa', '6630rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):43,
        ('0.5MPa', '8565rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):44,
        ('0.5MPa', '9210rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):45,
        ('0.1MPa', '6630rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):46,
        ('0.1MPa', '8565rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):47,
        ('0.1MPa', '9210rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):48,
        ('0.3MPa', '6630rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):49,
        ('0.3MPa', '8565rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):50,
        ('0.3MPa', '9210rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):51,
        ('0.5MPa', '6630rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):52,
        ('0.5MPa', '8565rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):53,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):54,
        ('0.1MPa', '6630rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):55,
        ('0.1MPa', '8565rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):56,
        ('0.1MPa', '9210rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):57,
        ('0.3MPa', '6630rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):58,
        ('0.3MPa', '8565rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):59,
        ('0.3MPa', '9210rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):60,
        ('0.5MPa', '6630rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):61,
        ('0.5MPa', '8565rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):62,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):63,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '35°', '1'):64,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '41°', '1'):65,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '38°', '2'):66,
        ('0.5MPa', '9210rpm', '无织构', '无节流环', '0.5mm', '38°', '3'):67,
    }

    rrdata = {
        ('0.1MPa', '6630rpm', '无织构', '2mm'):1,
        ('0.2MPa', '8565rpm', '无织构', '2mm'):2,
        ('0.3MPa', '9210rpm', '无织构', '2mm'):3,
        ('0.1MPa', '6630rpm', '人字槽', '2mm'):4,
        ('0.2MPa', '8565rpm', '人字槽', '2mm'):5,
        ('0.3MPa', '9210rpm', '人字槽', '2mm'):6,
        ('0.1MPa', '6630rpm', '螺旋槽', '2mm'):7,
        ('0.2MPa', '8565rpm', '螺旋槽', '2mm'):8,
        ('0.3MPa', '9210rpm', '螺旋槽', '2mm'):9,
        ('0.1MPa', '6630rpm', '无织构', '3mm'):10,
        ('0.2MPa', '8565rpm', '无织构', '3mm'):11,
        ('0.3MPa', '9210rpm', '无织构', '3mm'):12
    }

    jhdata = {
        ('18835rpm', '0.25MPa', '0.7mm', '无织构', '14.5°'):1,
        ('21255rpm', '0.25MPa', '0.7mm', '无织构', '14.5°'):2,
        ('22600rpm', '0.25MPa', '0.7mm', '无织构', '14.5°'):3,
        ('23950rpm', '0.25MPa', '0.7mm', '无织构', '14.5°'):4,
        ('25560rpm', '0.25MPa', '0.7mm', '无织构', '14.5°'):5,
        ('26906rpm', '0.25MPa', '0.7mm', '无织构', '14.5°'):6,
        ('18835rpm', '0.3MPa', '0.7mm', '无织构', '14.5°'):7,
        ('21255rpm', '0.3MPa', '0.7mm', '无织构', '14.5°'):8,
        ('22600rpm', '0.3MPa', '0.7mm', '无织构', '14.5°'):9,
        ('23950rpm', '0.3MPa', '0.7mm', '无织构', '14.5°'):10,
        ('25560rpm', '0.3MPa', '0.7mm', '无织构', '14.5°'):11,
        ('26906rpm', '0.3MPa', '0.7mm', '无织构', '14.5°'):12,
        ('18835rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):13,
        ('21255rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):14,
        ('22600rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):15,
        ('23950rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):16,
        ('25560rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):17,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):18,
        ('18835rpm', '0.25MPa', '0.7mm', '激光脸(改)', '14.5°'):19,
        ('21255rpm', '0.25MPa', '0.7mm', '激光脸(改)', '14.5°'):20,
        ('22600rpm', '0.25MPa', '0.7mm', '激光脸(改)', '14.5°'):21,
        ('23950rpm', '0.25MPa', '0.7mm', '激光脸(改)', '14.5°'):22,
        ('25560rpm', '0.25MPa', '0.7mm', '激光脸(改)', '14.5°'):23,
        ('26906rpm', '0.25MPa', '0.7mm', '激光脸(改)', '14.5°'):24,
        ('18835rpm', '0.3MPa', '0.7mm', '激光脸(改)', '14.5°'):25,
        ('21255rpm', '0.3MPa', '0.7mm', '激光脸(改)', '14.5°'):26,
        ('22600rpm', '0.3MPa', '0.7mm', '激光脸(改)', '14.5°'):27,
        ('23950rpm', '0.3MPa', '0.7mm', '激光脸(改)', '14.5°'):28,
        ('25560rpm', '0.3MPa', '0.7mm', '激光脸(改)', '14.5°'):29,
        ('26906rpm', '0.3MPa', '0.7mm', '激光脸(改)', '14.5°'):30,
        ('18835rpm', '0.35MPa', '0.7mm', '激光脸(改)', '14.5°'):31,
        ('21255rpm', '0.35MPa', '0.7mm', '激光脸(改)', '14.5°'):32,
        ('22600rpm', '0.35MPa', '0.7mm', '激光脸(改)', '14.5°'):33,
        ('23950rpm', '0.35MPa', '0.7mm', '激光脸(改)', '14.5°'):34,
        ('25560rpm', '0.35MPa', '0.7mm', '激光脸(改)', '14.5°'):35,
        ('26906rpm', '0.35MPa', '0.7mm', '激光脸(改)', '14.5°'):36,
        ('18835rpm', '0.25MPa', '0.8mm', '无织构', '14.5°'):37,
        ('21255rpm', '0.25MPa', '0.8mm', '无织构', '14.5°'):38,
        ('22600rpm', '0.25MPa', '0.8mm', '无织构', '14.5°'):39,
        ('23950rpm', '0.25MPa', '0.8mm', '无织构', '14.5°'):40,
        ('25560rpm', '0.25MPa', '0.8mm', '无织构', '14.5°'):41,
        ('26906rpm', '0.25MPa', '0.8mm', '无织构', '14.5°'):42,
        ('18835rpm', '0.3MPa', '0.8mm', '无织构', '14.5°'):43,
        ('21255rpm', '0.3MPa', '0.8mm', '无织构', '14.5°'):44,
        ('22600rpm', '0.3MPa', '0.8mm', '无织构', '14.5°'):45,
        ('23950rpm', '0.3MPa', '0.8mm', '无织构', '14.5°'):46,
        ('25560rpm', '0.3MPa', '0.8mm', '无织构', '14.5°'):47,
        ('26906rpm', '0.3MPa', '0.8mm', '无织构', '14.5°'):48,
        ('18835rpm', '0.35MPa', '0.8mm', '无织构', '14.5°'):49,
        ('21255rpm', '0.35MPa', '0.8mm', '无织构', '14.5°'):50,
        ('22600rpm', '0.35MPa', '0.8mm', '无织构', '14.5°'):51,
        ('23950rpm', '0.35MPa', '0.8mm', '无织构', '14.5°'):52,
        ('25560rpm', '0.35MPa', '0.8mm', '无织构', '14.5°'):53,
        ('26906rpm', '0.35MPa', '0.8mm', '无织构', '14.5°'):54,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构', '11.5°'):55,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构', '14.5°'):56,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构', '17.5°'):57
    }

    jrdata = {
        ('18835rpm', '41.4m/s', '无织构', '1mm'):1,
        ('21255rpm', '41.4m/s', '无织构', '1mm'):2,
        ('22600rpm', '41.4m/s', '无织构', '1mm'):3,
        ('23950rpm', '41.4m/s', '无织构', '1mm'):4,
        ('25560rpm', '41.4m/s', '无织构', '1mm'):5,
        ('26906rpm', '41.4m/s', '无织构', '1mm'):6,
        ('18835rpm', '49.89m/s', '无织构', '1mm'):7,
        ('21255rpm', '49.89m/s', '无织构', '1mm'):8,
        ('22600rpm', '49.89m/s', '无织构', '1mm'):9,
        ('23950rpm', '49.89m/s', '无织构', '1mm'):10,
        ('25560rpm', '49.89m/s', '无织构', '1mm'):11,
        ('26906rpm', '49.89m/s', '无织构', '1mm'):12,
        ('18835rpm', '41.4m/s', '新槽型', '1mm'):13,
        ('21255rpm', '41.4m/s', '新槽型', '1mm'):14,
        ('22600rpm', '41.4m/s', '新槽型', '1mm'):15,
        ('23950rpm', '41.4m/s', '新槽型', '1mm'):16,
        ('25560rpm', '41.4m/s', '新槽型', '1mm'):17,
        ('26906rpm', '41.4m/s', '新槽型', '1mm'):18,
        ('18835rpm', '49.89m/s', '新槽型', '1mm'):19,
        ('21255rpm', '49.89m/s', '新槽型', '1mm'):20,
        ('22600rpm', '49.89m/s', '新槽型', '1mm'):21,
        ('23950rpm', '49.89m/s', '新槽型', '1mm'):22,
        ('25560rpm', '49.89m/s', '新槽型', '1mm'):23,
        ('26906rpm', '49.89m/s', '新槽型', '1mm'):24
    }

    @classmethod
    def get_value(cls,params,i):
        """根据参数组合和实验类型获取对应的实验数据标识符。

        Args:
            params (tuple): 参数组合元组，顺序必须与对应实验类型的参数顺序一致。
            i (int): 实验类型索引，取值范围为0-3。
                0: 增压泵滑油端
                1: 增压泵燃油端
                2: 加力泵滑油端
                3: 加力泵燃油端

        Returns:
            int or str: 如果找到对应的参数组合，返回实验数据标识符(ID)；
                如果未找到，返回字符串'id not found'。
        """
        if i == 0:
            return cls.rhdata.get(params, 'id not found')
        elif i == 1:
            return cls.rrdata.get(params, 'id not found')
        elif i == 2:
            return cls.jhdata.get(params, 'id not found')
        elif i == 3:
            return cls.jrdata.get(params, 'id not found')


class QueryWindow:
    """查询窗口类，用于显示和查询机械密封装置的仿真结果。
    
    该类负责创建和管理查询窗口，包含四个不同的查询框架，每个框架对应
    不同类型的机械密封装置参数查询。
    
    Attributes:
        master: 父窗口对象。
        subwindow: 查询子窗口对象。
        images: 存储图片引用的字典，避免垃圾回收。
        combo_vars: 存储下拉框变量的字典。
    """
    
    def __init__(self, master):
        """初始化查询窗口。
        
        Args:
            master: 父窗口对象。
        """
        
        self.master = master
        self.subwindow = None
        self.images = {}
        self.combo_vars = {}
        
    def open(self):
        """打开查询窗口。
        
        如果窗口已存在则前置显示，否则创建新的查询窗口。
        """
        
        # 如果窗口存在则前置显示
        if self.subwindow and self.subwindow.winfo_exists():
            self.subwindow.lift()
            self.subwindow.focus_force()
            print('子窗口已存在')
            return
        else:
            print('子窗口不存在，正在新建一个子窗口')
            # 创建新窗口
            self.subwindow = tkinter.Toplevel(self.master)
            self.subwindow.title('机械密封装置仿真APP:计算结果查询')
            self.subwindow.geometry('1000x600')
            self.subwindow.resizable(False, False)
            
            
            # 注册关闭事件处理
            self.subwindow.protocol("WM_DELETE_WINDOW", self.close)
            
            # 创建界面内容
            self.create_widgets()
            print('子窗口创建成功')
        
    def close(self):
        """安全关闭窗口。
        
        销毁所有子控件并清除相关引用。
        """
        
        if self.subwindow:
            # 清除所有子控件
            print('正在关闭子窗口')
            for widget in self.subwindow.winfo_children():
                widget.destroy()
            self.subwindow.destroy()
            self.subwindow = None
            # 清除下拉框变量引用
            self.combo_vars = {}
            print('子窗口已关闭')
        else:
            print('子窗口不存在，无法关闭')
        
    def get_result(self, frame_index):
        """获取指定框架中下拉框的值并调用对应的处理函数。
        
        根据用户选择的参数组合，查找对应的实验结果，并在找到结果时显示
        相关的云图图像。
        
        Args:
            frame_index: 框架索引，取值范围为0-3，对应不同的机械密封装置类型。
            
        Raises:
            显示警告对话框当参数组合不存在或结果未录入时。
        """
        
        param_dict=[]
        # 获取该框架下的参数字典
        for key in DictData.index_for_get(frame_index):
            # 获取每个下拉框的值
            param = self.combo_vars[f'frame{frame_index}_{key}'].get()
            param_dict.append(param)
        print(f'正在获取第{frame_index}个框架的查询结果')
        print(param_dict)
        id = ExperimentData.get_value(tuple(param_dict), frame_index)
        print(id)
        parentPath = os.path.dirname(os.getcwd())
        print(f'父目录路径: {parentPath}')
        if id == 'id not found':
            tkinter.messagebox.showwarning('提示', '您所选择的组合不存在。\n请重新输入。')
        elif not os.path.exists(parentPath + f'\\source\\query\\{frame_index+1}.{id}.1.png'):
            tkinter.messagebox.showwarning('提示', '您所选择的模型计算结果未录入，请等待录入。')
        else:
            result_window = tkinter.Toplevel()
            result_window.title('查询结果')
            result_window.geometry('600x350')
            label1 = tkinter.Label(result_window, text='流域流动截面云图', font=('黑体', 20))
            label1.grid(row=0, column=0)
            result1 = tkinter.PhotoImage(file=parentPath + f'\\source\\query\\{frame_index+1}.{id}.1.png')
            result1_label = tkinter.Label(result_window, image=result1)
            result1_label.grid(row=1, column=0)
            label2 = tkinter.Label(result_window, text='密封副温度分布云图', font=('黑体', 20))
            label2.grid(row=0, column=1)
            result2 = tkinter.PhotoImage(file=parentPath + f'\\source\\query\\{frame_index+1}.{id}.2.png')
            result2_label = tkinter.Label(result_window, image=result2)
            result2_label.grid(row=1, column=1)
            result_window.mainloop()
        
        
    def create_widgets(self):
        """创建查询窗口中的组件。
        
        包括标题图片、四个查询框架（每个框架包含参数下拉框和查询按钮）
        以及底部图片。
        """

        # 设置窗口标题图片
        try:
            self.images['titleQuery'] = tkinter.PhotoImage(file='source\\img\\titleQuery.png')
            title_label = tkinter.Label(self.subwindow, image=self.images['titleQuery'])
            title_label.grid(row=0, column=0, columnspan=4)
        except Exception as e:
            print(f'图片加载失败:{e}')
            tkinter.Label(self.subwindow, text='查询窗口标题', font=('黑体', 24)).grid(row=0, column=0, columnspan=4)


        # 创建四个查询框架
        frame = []
        for column_index in range(4):
            subframe = tkinter.Frame(self.subwindow, bd=6, bg='#DAE3F3', relief='groove', height=350, width=230,
                                  highlightcolor='red',
                                  highlightthickness=2)
            subframe.grid_propagate(0)
            subframe.grid(row=1, column=column_index)
            frame.append(subframe)

        title = ['燃油增压泵滑油端', '燃油增压泵燃油端', '加力燃油泵滑油端', '加力燃油泵燃油端']
        # 创建label和combobox
        for i in range(4):
            title_label = tkinter.Label(frame[i], text=title[i], font=('黑体',18,'bold'), bg='#DAE3F3',
                                        foreground='#0a1220')
            title_label.grid(row=0, column=0, columnspan=2)
            
            row_index = 1
            for key, value in DictData.index_for_get(i).items():
                # 为每个下拉框创建stringvar
                var_id = f'frame{i}_{key}'
                self.combo_vars[var_id] = tkinter.StringVar()
                # 为每个下拉框创建名称label
                label = tkinter.Label(frame[i], text=key, pady=6, bg='#DAE3F3')
                label.grid(row=row_index, column=0)
                
                # 创建下拉框并绑定stringvar
                combobox = ttk.Combobox(frame[i], textvariable=self.combo_vars[var_id], width=10)
                combobox['values'] = value
                combobox.grid(row=row_index, column=1)
                
                # 设置默认值
                if value:
                    combobox.current(0)

                row_index += 1
                
            # 创建查询（运行）按钮
            run_button = tkinter.Button(frame[i], text=f'{title[i]}\n获取结果', font=('宋体',14,'bold'), bg='#acafc9', 
                                        command=lambda frame_index=i : self.get_result(frame_index))
            run_button.grid(row=row_index, column=0, columnspan=2)
            

        # 设置底部图片
        try:
            self.images['bottomQuery'] = tkinter.PhotoImage(file='source\\img\\QueryBottom.png')
            bottom_label = tkinter.Label(self.subwindow, image=self.images['bottomQuery'])
            bottom_label.grid(row=2, column=0, columnspan=4)
        except Exception as e:
            print(f'底部图片加载失败:{e}')
            # 创建占位符标签
            tkinter.Label(self.subwindow, text='查询窗口底部图片', font=('黑体', 14)).grid(row=2, column=0, columnspan=4)
        
        
