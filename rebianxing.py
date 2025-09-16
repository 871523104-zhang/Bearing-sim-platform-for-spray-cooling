import tkinter
from tkinter import ttk
import os

# 定义标题常量
TITLES = ['燃油增压泵滑油端', '燃油增压泵燃油端', '加力燃油泵滑油端', '加力燃油泵燃油端']

# 使用类组织数据结构
class RBXDictData:
    """热变形参数选项数据存储类。

    该类包含四种不同框架下的参数选项字典，每个字典的键为参数名称，
    值为该参数对应的可选值元组。

    Attributes:
        rh_dict (dict): RH类型参数选项，包含压力、转速等参数的可选值。
        rr_dict (dict): RR类型参数选项，包含压力、转速等参数的可选值。
        jh_dict (dict): JH类型参数选项，包含转速、压力等参数的可选值。
        jr_dict (dict): JR类型参数选项，包含转速、流速等参数的可选值。
    """
    
    rh_dict = {'压力': ('0.1MPa', '0.3MPa', '0.5MPa'),
              '转速': ('6630rpm', '8565rpm', '9210rpm'),
              '节流环间隙\n喷淋管径': ('无，0.6mm', '0.5mm，0.5mm', '1mm，0.5mm')}
    
    rr_dict = {'压力': ('0.1MPa', '0.2MPa', '0.3MPa'),
              '转速': ('6630rpm', '8565rpm', '9210rpm'),
              '织构': ('无织构', '人字槽', '螺旋槽'),
              '出口直径': ('2mm', '3mm(仅无织构)')}
    
    jh_dict = {'转速': ('18835rpm', '21255rpm', '22600rpm', '23950rpm', '25560rpm', '26906rpm'),
               '压力': ('0.25MPa', '0.3MPa', '0.35MPa'),
               '入口管径': ('0.7mm', '0.8mm'),
               '织构': ('无织构', '激光脸(改) (仅0.7mm)')}
    
    jr_dict = {'转速': ('18835rpm', '21255rpm', '22600rpm', '23950rpm', '25560rpm', '26906rpm'),
               '流速': ('41.4m/s', '49.89m/s'),
               '织构，进口管径': ('无织构，1mm', '新槽型，1mm')}

    @classmethod
    def get_dict(cls, frame_index):
        """根据框架索引获取对应的参数字典。

        Args:
            frame_index (int): 框架索引号，取值范围为0-3，分别对应：
                0: rh_dict
                1: rr_dict
                2: jh_dict
                3: jr_dict

        Returns:
            dict: 对应框架索引的参数选项字典。

        Raises:
            ValueError: 当输入的frame_index不在0-3范围内时抛出。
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

class RBXExperimentData:
    """热变形实验数据存储类。
    
    该类包含四种不同框架下的实验数据字典，每个字典的键为参数组合的元组，
    值为对应的实验ID编号。
    
    Attributes:
        rhdata (dict): RH类型实验数据，键为(压力, 转速, 节流环间隙, 喷淋管径)元组，
            值为实验ID。
        rrdata (dict): RR类型实验数据，键为(压力, 转速, 织构, 出口直径)元组，值为实验ID。
        jhdata (dict): JH类型实验数据，键为(转速, 压力, 入口管径, 织构, 喷淋角度)元组，值为实验ID。
        jrdata (dict): JR类型实验数据，键为(流速, 转速, 织构, 进口管径)元组，值为实验ID。
    """
    
    rhdata = {
        ('0.1MPa', '6630rpm', '0.5mm，0.5mm'):28,
        ('0.1MPa', '8565rpm', '0.5mm，0.5mm'):29,
        ('0.1MPa', '9210rpm', '0.5mm，0.5mm'):30,
        ('0.3MPa', '6630rpm', '0.5mm，0.5mm'):31,
        ('0.3MPa', '8565rpm', '0.5mm，0.5mm'):32,
        ('0.3MPa', '9210rpm', '0.5mm，0.5mm'):33,
        ('0.5MPa', '6630rpm', '0.5mm，0.5mm'):34,
        ('0.5MPa', '8565rpm', '0.5mm，0.5mm'):35,
        ('0.5MPa', '9210rpm', '0.5mm，0.5mm'):36,
        
        ('0.1MPa', '6630rpm', '1mm，0.5mm'):37,
        ('0.1MPa', '8565rpm', '1mm，0.5mm'):38,
        ('0.1MPa', '9210rpm', '1mm，0.5mm'):39,
        ('0.3MPa', '6630rpm', '1mm，0.5mm'):40,
        ('0.3MPa', '8565rpm', '1mm，0.5mm'):41,
        ('0.3MPa', '9210rpm', '1mm，0.5mm'):42,
        ('0.5MPa', '6630rpm', '1mm，0.5mm'):43,
        ('0.5MPa', '8565rpm', '1mm，0.5mm'):44,
        ('0.5MPa', '9210rpm', '1mm，0.5mm'):45,
        
        ('0.1MPa', '6630rpm', '无节流环，0.6mm'):46,
        ('0.1MPa', '8565rpm', '无节流环，0.6mm'):47,
        ('0.1MPa', '9210rpm', '无节流环，0.6mm'):48,
        ('0.3MPa', '6630rpm', '无节流环，0.6mm'):49,
        ('0.3MPa', '8565rpm', '无节流环，0.6mm'):50,
        ('0.3MPa', '9210rpm', '无节流环，0.6mm'):51,
        ('0.5MPa', '6630rpm', '无节流环，0.6mm'):52,
        ('0.5MPa', '8565rpm', '无节流环，0.6mm'):53,
        ('0.5MPa', '9210rpm', '无节流环，0.6mm'):54,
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
        ('0.1MPa', '6630rpm', '无织构', '3mm(仅无织构)'):10,
        ('0.2MPa', '8565rpm', '无织构', '3mm(仅无织构)'):11,
        ('0.3MPa', '9210rpm', '无织构', '3mm(仅无织构)'):12
    }
    
    jhdata = {
        ('18835rpm', '0.25MPa', '0.7mm', '无织构'):1,
        ('21255rpm', '0.25MPa', '0.7mm', '无织构'):2,
        ('22600rpm', '0.25MPa', '0.7mm', '无织构'):3,
        ('23950rpm', '0.25MPa', '0.7mm', '无织构'):4,
        ('25560rpm', '0.25MPa', '0.7mm', '无织构'):5,
        ('26906rpm', '0.25MPa', '0.7mm', '无织构'):6,
        ('18835rpm', '0.3MPa', '0.7mm', '无织构'):7,
        ('21255rpm', '0.3MPa', '0.7mm', '无织构'):8,
        ('22600rpm', '0.3MPa', '0.7mm', '无织构'):9,
        ('23950rpm', '0.3MPa', '0.7mm', '无织构'):10,
        ('25560rpm', '0.3MPa', '0.7mm', '无织构'):11,
        ('26906rpm', '0.3MPa', '0.7mm', '无织构'):12,
        ('18835rpm', '0.35MPa', '0.7mm', '无织构'):13,
        ('21255rpm', '0.35MPa', '0.7mm', '无织构'):14,
        ('22600rpm', '0.35MPa', '0.7mm', '无织构'):15,
        ('23950rpm', '0.35MPa', '0.7mm', '无织构'):16,
        ('25560rpm', '0.35MPa', '0.7mm', '无织构'):17,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构'):18,
        ('18835rpm', '0.25MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):19,
        ('21255rpm', '0.25MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):20,
        ('22600rpm', '0.25MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):21,
        ('23950rpm', '0.25MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):22,
        ('25560rpm', '0.25MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):23,
        ('26906rpm', '0.25MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):24,
        ('18835rpm', '0.3MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):25,
        ('21255rpm', '0.3MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):26,
        ('22600rpm', '0.3MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):27,
        ('23950rpm', '0.3MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):28,
        ('25560rpm', '0.3MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):29,
        ('26906rpm', '0.3MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):30,
        ('18835rpm', '0.35MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):31,
        ('21255rpm', '0.35MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):32,
        ('22600rpm', '0.35MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):33,
        ('23950rpm', '0.35MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):34,
        ('25560rpm', '0.35MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):35,
        ('26906rpm', '0.35MPa', '0.7mm', '激光脸(改) (仅0.7mm)'):36,
        ('18835rpm', '0.25MPa', '0.8mm', '无织构'):37,
        ('21255rpm', '0.25MPa', '0.8mm', '无织构'):38,
        ('22600rpm', '0.25MPa', '0.8mm', '无织构'):39,
        ('23950rpm', '0.25MPa', '0.8mm', '无织构'):40,
        ('25560rpm', '0.25MPa', '0.8mm', '无织构'):41,
        ('26906rpm', '0.25MPa', '0.8mm', '无织构'):42,
        ('18835rpm', '0.3MPa', '0.8mm', '无织构'):43,
        ('21255rpm', '0.3MPa', '0.8mm', '无织构'):44,
        ('22600rpm', '0.3MPa', '0.8mm', '无织构'):45,
        ('23950rpm', '0.3MPa', '0.8mm', '无织构'):46,
        ('25560rpm', '0.3MPa', '0.8mm', '无织构'):47,
        ('26906rpm', '0.3MPa', '0.8mm', '无织构'):48,
        ('18835rpm', '0.35MPa', '0.8mm', '无织构'):49,
        ('21255rpm', '0.35MPa', '0.8mm', '无织构'):50,
        ('22600rpm', '0.35MPa', '0.8mm', '无织构'):51,
        ('23950rpm', '0.35MPa', '0.8mm', '无织构'):52,
        ('25560rpm', '0.35MPa', '0.8mm', '无织构'):53,
        ('26906rpm', '0.35MPa', '0.8mm', '无织构'):54,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构'):55,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构'):56,
        ('26906rpm', '0.35MPa', '0.7mm', '无织构'):57
    }
    
    jrdata = {
        ('41.4m/s', '18835rpm', '无织构，1mm'):1,
        ('41.4m/s', '21255rpm', '无织构，1mm'):2,
        ('41.4m/s', '22600rpm', '无织构，1mm'):3,
        ('41.4m/s', '23950rpm', '无织构，1mm'):4,
        ('41.4m/s', '25560rpm', '无织构，1mm'):5,
        ('41.4m/s', '26906rpm', '无织构，1mm'):6,
        ('49.89m/s', '18835rpm', '无织构，1mm'):7,
        ('49.89m/s', '21255rpm', '无织构，1mm'):8,
        ('49.89m/s', '22600rpm', '无织构，1mm'):9,
        ('49.89m/s', '23950rpm', '无织构，1mm'):10,
        ('49.89m/s', '25560rpm', '无织构，1mm'):11,
        ('49.89m/s', '26906rpm', '无织构，1mm'):12,
        ('41.4m/s', '18835rpm', '新槽型，1mm'):13,
        ('41.4m/s', '21255rpm', '新槽型，1mm'):14,
        ('41.4m/s', '22600rpm', '新槽型，1mm'):15,
        ('41.4m/s', '23950rpm', '新槽型，1mm'):16,
        ('41.4m/s', '25560rpm', '新槽型，1mm'):17,
        ('41.4m/s', '26906rpm', '新槽型，1mm'):18
    }

    @classmethod
    def get_id(cls, params, frame_index):
        """根据参数组合和框架索引获取对应的实验ID。
        
        Args:
            params (tuple): 参数组合元组，格式需与对应框架的数据字典键格式一致。
            frame_index (int): 框架索引号，取值范围为0-3，分别对应：
                0: rhdata (RH类型)
                1: rrdata (RR类型)
                2: jhdata (JH类型)
                3: jrdata (JR类型)
                
        Returns:
            int or str: 如果找到对应参数组合，返回实验ID；否则返回字符串'id not found'。
            
        Raises:
            ValueError: 当输入的frame_index不在0-3范围内时抛出。
        """
        
        if frame_index == 0:
            return cls.rhdata.get(params, 'id not found')
        elif frame_index == 1:
            return cls.rrdata.get(params, 'id not found')
        elif frame_index == 2:
            return cls.jhdata.get(params, 'id not found')
        elif frame_index == 3:
            return cls.jrdata.get(params, 'id not found')

class RBXWindow:
    """热变形仿真窗口类。
    
    该类创建一个包含四个参数框架的热变形仿真窗口，每个框架对应不同类型的仿真参数。
    用户可以选择参数组合并查看对应的热变形仿真结果。
    
    Attributes:
        master: 父窗口对象。
        window: 主窗口对象。
        images: 存储图片引用的字典。
        combo_vars: 存储下拉框变量的字典。

    """
    
    def __init__(self, master):
        """初始化热变形仿真窗口。
        
        Args:
            master: 父窗口对象。
        """
        
        self.master = master
        self.subwindow = None
        self.parentPath = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
        self.combo_vars = {}
        self.images = {}        

    def open(self):
        """打开热变形仿真窗口。
        
        如果窗口已存在，则将其提升到前台并聚焦；否则创建新窗口。
        窗口设置为固定大小1000x600，不可调整大小，并设置关闭协议。
        """
        if self.subwindow and self.subwindow.winfo_exists():
            self.subwindow.lift()
            self.subwindow.focus_force()
            return
        else:
            self.subwindow = tkinter.Toplevel(self.master)
            self.subwindow.title('机械密封装置仿真APP:热变形仿真')
            self.subwindow.geometry('1000x600')
            self.subwindow.resizable(False, False)
            self.subwindow.protocol("WM_DELETE_WINDOW", self.close)
            self.create_widgets()
        
    def close(self):
        """安全关闭热变形仿真窗口。
        
        销毁所有子组件，重置下拉菜单变量字典，并释放窗口引用。
        """
        if self.subwindow:
            for widget in self.subwindow.winfo_children():
                widget.destroy()
            self.subwindow.destroy()
            self.subwindow = None
            self.combo_vars = {}

    def create_widgets(self):
        """创建窗口组件。
        
        创建标题图片、四个参数框架和底部图片。
        如果图片加载失败，则使用文本标签替代。
        """
        
        # 标题图片
        try:
            self.images['titleRBX'] = tkinter.PhotoImage(file='source\\img\\titleRBX.png')
            title_label = tkinter.Label(self.subwindow, image=self.images['titleRBX'])
            title_label.grid(row=0, column=0, columnspan=4)
        except Exception as e:
            print(f'标题图片加载失败: {e}')
            tkinter.Label(self.subwindow, text='热变形仿真', font=('黑体', 24)).grid(row=0, column=0, columnspan=4)

        # 创建四个框架
        self.frames = []
        for i in range(4):
            frame = tkinter.Frame(self.subwindow, bd=6, bg='#DAE3F3', relief='groove', 
                                 height=350, width=230, highlightcolor='red', highlightthickness=2)
            frame.grid_propagate(0)
            frame.grid(row=1, column=i)
            self.frames.append(frame)
            
            # 创建框架内组件
            self.create_frame_content(i)

        # 底部图片
        try:
            self.images['bottomRBX'] = tkinter.PhotoImage(file='source\\img\\QueryBottom.png')
            bottom_label = tkinter.Label(self.subwindow, image=self.images['bottomRBX'])
            bottom_label.grid(row=2, column=0, columnspan=4)
        except Exception as e:
            print(f'底部图片加载失败: {e}')
            tkinter.Label(self.subwindow, text='热变形仿真底部', font=('黑体', 14)).grid(row=2, column=0, columnspan=4)

    def create_frame_content(self, frame_index):
        """为指定框架创建内容。
        
        Args:
            frame_index (int): 框架索引号，取值范围为0-3。
        """
        
        frame = self.frames[frame_index]
        
        # 标题标签
        title_label = tkinter.Label(frame, text=TITLES[frame_index], 
                                   font=('黑体', 18, 'bold'), bg='#DAE3F3', foreground='#0a1220')
        title_label.grid(row=0, column=0, columnspan=2)
        
        # 获取参数字典
        param_dict = RBXDictData.get_dict(frame_index)
        row_index = 1
        
        # 创建参数标签和下拉框
        for key, options in param_dict.items():
            # 参数标签
            label = tkinter.Label(frame, text=key, pady=6, bg='#DAE3F3')
            label.grid(row=row_index, column=0)
            
            # 下拉框变量
            var = tkinter.StringVar()
            self.combo_vars[(frame_index, key)] = var
            
            # 下拉框
            combobox = ttk.Combobox(frame, textvariable=var, width=10)
            combobox['values'] = options
            combobox.current(0)
            combobox.grid(row=row_index, column=1)
            
            row_index += 1
        
        # 查询按钮
        button = tkinter.Button(frame, text=f'{TITLES[frame_index]}\n获取结果', 
                               font=('宋体', 14, 'bold'), bg='#acafc9',
                               command=lambda idx=frame_index: self.get_result(idx))
        button.grid(row=row_index, column=0, columnspan=2)

    def get_result(self, frame_index):
        """获取并显示指定框架的结果。
        
        Args:
            frame_index (int): 框架索引号，取值范围为0-3。
        """
        
        # 收集参数值
        param_dict = RBXDictData.get_dict(frame_index)
        params = []
        for key in param_dict.keys():
            params.append(self.combo_vars[(frame_index, key)].get())
        param_tuple = tuple(params)
        
        # 获取ID
        id = RBXExperimentData.get_id(param_tuple, frame_index)
        
        # 检查ID有效性
        if id == 'id not found':
            tkinter.messagebox.showwarning('提示', '您所选择的组合不存在。\n请重新输入。')
            return
            
        filefolder_path = self.parentPath + f'\\source\\rebianxing\\{frame_index+1}\\{frame_index+1}.{id}'
        print(filefolder_path)
        if os.path.exists(filefolder_path):
            pass
        else:
            tkinter.messagebox.showwarning('提示', '图片文件不存在。\n您所选择的模型计算结果可能未录入，请等待录入。')
            return
            
        # 显示结果窗口
        self.show_result_window(frame_index, id, filefolder_path)

    def show_result_window(self, frame_index, id, filefolder_path):
        """显示结果窗口。
        
        Args:
            frame_index (int): 框架索引号，取值范围为0-3。
            id: 实验ID编号。
        """
        
        result_window = tkinter.Toplevel(self.subwindow)
        result_window.title('查询结果')
        result_window.geometry('1600x600')
        
        # 标题
        title_label = tkinter.Label(result_window, text=f'{TITLES[frame_index]}热变形', 
                                   font=('黑体', 20))
        title_label.grid(row=0, column=0, columnspan=3)
        
        # 加载并显示三张图片
        images = []
        for i in range(1, 4):
            try:
                base_path = filefolder_path + f'\\{frame_index+1}.{id}.{i}'
                png_path = base_path + '.png'
                jpg_path = base_path + '.jpg'
                
                if os.path.exists(png_path):
                    img_path = png_path
                elif os.path.exists(jpg_path):
                    img_path = jpg_path 
                      
                print(img_path)
                
                img = tkinter.PhotoImage(file=img_path)
                images.append(img)  # 保存引用
                label = tkinter.Label(result_window, image=img)
                label.grid(row=1, column=i-1)
                label.image = img  # 保持引用
            except Exception as e:
                print(f'图片加载失败: {e}')
                label = tkinter.Label(result_window, text=f'图片 {i} 加载失败', font=('宋体', 16))
                label.grid(row=1, column=i-1)
