import os
import time
import win32com.client
import pythoncom
import tkinter
import tkinter.ttk
import tkinter.messagebox
from attributes import *
import subprocess
import winreg
import configparser

class Minganxing_window:
    """敏感性分析窗口类，用于配置模拟参数和材料属性。

    该类创建一个Tkinter窗口界面，用于设置ANSYS Fluent模拟相关的参数，
    包括材料属性、边界条件、解决方案设置等。

    Attributes:
        master (Tk): 主窗口对象。
        subwindow (Tk or None): 子窗口对象，初始为None。
        parentPath (str): 父目录的绝对路径。
        images (dict): 存储图像资源的字典。
        combo_vars (dict): 存储下拉菜单变量的字典。
        userDefineToRead (list): 用户自定义读取列表。
        properties (dict): 存储属性配置的字典。
        geometry_var (str): 几何参数变量。
        iteration_var (str): 迭代次数变量。
        spaceclaim_path (str): SpaceClaim软件路径。
        fluent_path (str): Fluent软件路径。
        property_configs (list): 属性配置列表。
        label_configs (list): 标签配置列表。
    """
    
    def __init__(self, master):
        """初始化敏感性分析窗口。

        Args:
            master (Tk): 主窗口对象，用于创建子窗口。
        """
        
        self.master = master
        self.subwindow = None
        self.parentPath = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
        self.images = {}
        self.combo_vars = {}
        self.userDefineToRead = []  
        self.properties = {}  
        self.geometry_var = None  # 新增几何参数变量
        self.iteration_var = None  # 新增迭代次数变量
        
        config = configparser.ConfigParser()
        config.read('ansys_paths.ini')
        self.spaceclaim_path = config.get('PATHS', 'spaceclaim')
        self.fluent_path = config.get('PATHS', 'fluent')
        
        # 定义属性配置
        self.property_configs = [
            {'name': '模型标签行', 'default': '模型标签行', 'frame': 0},
            {'name': 'VOF表面张力系数(N/m)', 'default': '0.072', 'frame': 0},
            {'name': '能量方程', 'default': 'y', 'frame': 0},
            {'name': '燃油标签行', 'default': '燃油标签行', 'frame': 0},
            {'name': '燃油密度(kg/m^3)', 'default': '971.23', 'frame': 0},
            {'name': '燃油比热容(J/kgK)', 'default': '1940', 'frame': 0},
            {'name': '燃油热导率(W/mK)', 'default': '0.1524', 'frame': 0},
            {'name': '燃油粘度(kg/ms)', 'default': '0.009491', 'frame': 0},
            {'name': '燃油分子量(kg/mol)', 'default': '18.0152', 'frame': 0},
            {'name': '燃油参考温度(C)', 'default': '80', 'frame': 0},
            {'name': 'cr18标签行', 'default': 'cr18标签行', 'frame': 0},
            {'name': 'cr18密度(kg/m^3)', 'default': '7700', 'frame': 0},
            {'name': 'cr18比热容(J/kgK)', 'default': '480', 'frame': 0},
            {'name': 'cr18热导率(W/mK)', 'default': '29.3', 'frame': 0},
            {'name': 'm298k标签行', 'default': 'm298k标签行', 'frame': 1},
            {'name': 'm298k密度(kg/m^3)', 'default': '3080', 'frame': 1},
            {'name': 'm298k比热容(J/kgK)', 'default': '710', 'frame': 1},
            {'name': 'm298k热导率(W/mK)', 'default': '140', 'frame': 1},
            {'name': 'f-wall标签行', 'default': 'f-wall标签行', 'frame': 1},
            {'name': 'f-wall温度(C)', 'default': '26.85', 'frame': 1},
            {'name': 'f-wall壁厚度(mm)', 'default': '0', 'frame': 1},
            {'name': 'f-wall发热率(W/m^3)', 'default': '0', 'frame': 1},
            {'name': 'z-wall标签行', 'default': 'z-wall标签行', 'frame': 1},
            {'name': 'z-wall传热系数(W/m^2K)', 'default': '100', 'frame': 1},
            {'name': 'z-wall自由流温度(C)', 'default': '26.85', 'frame': 1},
            {'name': 'z-wall壁厚度(mm)', 'default': '0', 'frame': 1},
            {'name': 'z-wall发热率(W/m^3)', 'default': '0', 'frame': 1},
            {'name': 'outlet标签行', 'default': 'outlet标签行', 'frame': 2},
            {'name': 'outlet径向平衡压力分布', 'default': 'y', 'frame': 2},
            {'name': 'outlet表压(Pa)', 'default': '0', 'frame': 2},
            {'name': 'outlet回流总温(C)', 'default': '26.85', 'frame': 2},
            {'name': 'inlet标签行', 'default': 'inlet标签行', 'frame': 2},
            {'name': 'inlet总表压(Pa)', 'default': '100000', 'frame': 2},
            {'name': 'inlet超音速或初始化表压(Pa)', 'default': '0', 'frame': 2},
            {'name': 'inlet总温度(C)', 'default': '80', 'frame': 2},
            {'name': '解决方案动画标签行', 'default': '解决方案动画标签行', 'frame': 2},
            {'name': '记录间隔(iteration):', 'default': '20', 'frame': 2},
            {'name': '动画存储目录', 'default': 'F:/yuri_pyfulent_tkinter/result', 'frame': 2},
            {'name': '动画视图', 'default': '', 'frame': 2}
        ]
        # 定义标题标签配置列表（文本，frame索引，行号）
        self.label_configs = [
            ("模型:", 0, 0),
            ("材料:燃油", 0, 3),
            ("材料:cr18", 0, 10),
            ("材料:m298k", 1, 0),
            ("边界条件:f-wall", 1, 4),
            ("边界条件:z-wall", 1, 8),
            ("边界条件:outlet", 2, 0),
            ("边界条件:inlet", 2, 4),
            ("解决方案动画:", 2, 8)
        ]
        
        
    def open(self):
        """打开敏感性分析查询窗口。
        
        如果窗口已存在，则将其提升到前台并聚焦；否则创建新窗口。
        窗口设置为固定大小1000x550，不可调整大小，并设置关闭协议。
        """
        if self.subwindow and self.subwindow.winfo_exists():
            self.subwindow.lift()
            self.subwindow.focus_force()
            return
        else:
            self.subwindow = tkinter.Toplevel(self.master)
            self.subwindow.title('机械密封装置仿真APP:参数敏感性及参数优化仿真')
            self.subwindow.geometry('1000x550')
            self.subwindow.resizable(False, False)
            self.subwindow.protocol("WM_DELETE_WINDOW", self.close)
            self.create_widgets()
        
    def close(self):
        """安全关闭敏感性分析窗口。
        
        销毁所有子组件，重置下拉菜单变量字典，并释放窗口引用。
        """
        if self.subwindow:
            for widget in self.subwindow.winfo_children():
                widget.destroy()
            self.subwindow.destroy()
            self.subwindow = None
            self.combo_vars = {}
        
    def create_widgets(self):
        """创建并布局敏感性分析窗口的所有UI组件。
        
        该方法负责创建窗口中的所有控件，包括标题图片、下拉菜单、输入框、
        标签、按钮等，并按照网格布局进行排列。
        
        步骤:
          1. 设置窗口标题图片
          2. 创建基本模型选择控件
          3. 添加几何参数输入框
          4. 创建功能按钮
          5. 创建三个参数框架
          6. 批量创建标题标签
          7. 为每个属性创建输入控件
          8. 添加计算按钮和迭代次数输入
        """
        # 设置窗口图片
        try:
            self.images['titleMinganxing'] = tkinter.PhotoImage(file='source\\img\\titleMinganxing.png')
            title_label = tkinter.Label(self.subwindow, image=self.images['titleMinganxing'])
            title_label.grid(row=0, column=0, columnspan=4)
        except Exception:
            tkinter.Label(self.subwindow, text='参数敏感性仿真窗口标题').grid(row=0, column=0, columnspan=4)

        # 创建控件：step1选择基本模型
        step1Label = tkinter.Label(self.subwindow, text='①选择基本模型', **frameLabelAttributes)
        step1Label.grid(row=1, column=0, sticky='w', pady=10)
        step1Combobox = tkinter.ttk.Combobox(self.subwindow, width=20,
                                            values=['燃油泵增压滑油端', '燃油增压泵燃油端', '加力燃油泵滑油端', '加力燃油泵燃油端'])
        step1Combobox.grid(row=2, column=0, sticky='w', pady=10)
        step1Combobox.current(0)
        
        # 新增几何参数输入
        tkinter.Label(self.subwindow, text='几何参数:').grid(row=3, column=0, sticky='w')
        self.geometry_var = tkinter.StringVar()
        geometry_entry = tkinter.Entry(self.subwindow, width=10, textvariable=self.geometry_var)
        geometry_entry.grid(row=3, column=0, sticky='w', padx=80)
        
        # 创建控件：step2指定工作文件夹
        step2button = tkinter.Button(self.subwindow, text='②生成参数化模型文件', command=self.generateGeometry)
        step2button.grid(row=4, column=0, sticky='w', pady=10)
        step3button = tkinter.Button(self.subwindow, text='③生成网格', command=self.runMeshJournal)
        step3button.grid(row=5, column=0, sticky='w', pady=10)
        
        self.userDefineToRead = [step1Combobox]
        
        # 创建三个参数修改框架
        frame = []
        for column_index in range(3):
            subframe = tkinter.Frame(self.subwindow)
            subframe.grid(row=1, column=column_index+1, rowspan=9)
            frame.append(subframe)
        
        # 批量创建标题标签
        for config in self.label_configs:
            text, frame_idx, row = config
            label = tkinter.Label(frame[frame_idx], text=text, **titleLabelAttributes)
            label.grid(row=row, column=0, sticky='w', pady=5)

        # 为每个frame创建行计数器
        frame_row_counters = {0: 0, 1: 0, 2: 0}
        
        for config in self.property_configs:
            frame_id = config['frame']
            row_index = frame_row_counters[frame_id]
            
            # 跳过标签行
            if frame_id == 0 and row_index in [0, 3, 10]:
                frame_row_counters[frame_id] += 1
                continue
            elif frame_id == 1 and row_index in [0, 4, 8]:
                frame_row_counters[frame_id] += 1
                continue
            elif frame_id == 2 and row_index in [0, 4, 8]:
                frame_row_counters[frame_id] += 1
                continue
            
            # 创建标签
            label = tkinter.Label(frame[frame_id], 
                                  text=config['name'],
                                  **frameLabelAttributes)
            label.grid(row=row_index, 
                       column=0,
                       sticky='w',
                       pady=3)
            
            # 创建输入框和变量
            var = tkinter.StringVar(value=config['default'])
            key = config['name'].replace(' ', '_')
            
            if config['name'] != '动画视图':
                entry = tkinter.Entry(frame[frame_id],
                                    width=10,
                                    textvariable=var)
                entry.grid(row=row_index,
                        column=1,
                        sticky='w',
                        pady=3)
            else:
                view_combobox = tkinter.ttk.Combobox(frame[frame_id],
                                                     values=['front', 'back', 'left', 'right', 'top', 'bottom', 'isometric'],
                                                     width=8,
                                                     textvariable=var)
                view_combobox.grid(row=row_index, column=1, sticky='w', pady=3)
                self.combo_vars['animate_view'] = var
            
            # 存储变量引用
            self.properties[key] = var
            frame_row_counters[frame_id] += 1
            
        # 按钮
        expertModelButton = tkinter.Button(self.subwindow, text='④计算', **buttonAttributes,
                                           command=self.getVariablesAndRunSolution)
        expertModelButton.grid(row=6, column=0, sticky='w', pady=10)
        
        # 迭代次数输入
        iterationLabel = tkinter.Label(self.subwindow, text='迭代次数:', **frameLabelAttributes)
        iterationLabel.grid(row=7, column=0, sticky='w', pady=10)
        self.iteration_var = tkinter.StringVar(value='10')
        iterationEntry = tkinter.Entry(self.subwindow, width=10, textvariable=self.iteration_var)
        iterationEntry.grid(row=8, column=0, sticky='w', pady=10)
        

    def get_property_values(self):
        """获取当前对象所有属性的值。
    
        通过遍历properties字典中的所有变量，获取其当前值并返回。

        Returns:
            dict: 包含所有属性名称和对应当前值的字典，格式为{属性名: 属性值}
        """
        return {name: var.get() for name, var in self.properties.items()}
    
    def generateGeometry(self):
        """生成几何模型并处理相关文件。
    
        根据用户选择的模型类型，设置相应的文件路径和参数，修改几何尺寸，
        保存文件，并通过SpaceClaim进行后续处理。

        步骤包括：
        1. 获取基础模型选择和几何参数值
        2. 根据模型类型设置对应的文件路径和参数
        3. 通过SolidWorks API打开模型并修改指定尺寸
        4. 保存修改后的模型和装配体
        5. 启动SpaceClaim进行模型处理

        Raises:
            显示错误对话框: 当未选择有效模型类型时弹出错误提示

        Notes:
            此函数依赖于外部应用程序(SolidWorks和SpaceClaim)和特定文件结构
        """
        baseModel = self.userDefineToRead[0].get()
        geometry_value = float(self.geometry_var.get())
        
        # 根据选择的模型设置不同的文件路径和参数
        if baseModel == "燃油泵增压滑油端":
            modelPath = self.parentPath + r'\source\model\zengya\zengya_huayou\零件\喷淋外壳1.sldprt'
            assemblyPath = self.parentPath + r'\source\model\zengya\zengya_huayou\原尺寸\滑油.sldasm'
            xtPath = self.parentPath + r'\source\model\zengya\zengya_huayou\原尺寸\滑油.x_t'
            dimension_name = "D1@草图6"
            spaceclaimScriptPath = self.parentPath + r"\APP\source\journal\zyhy\rename.scscript"
            scdocPath = self.parentPath + r'\source\model\zengya\zengya_huayou\huayou.scdoc'
        elif baseModel == "燃油增压泵燃油端":
            modelPath = self.parentPath + r'\source\model\zengya\zengya_ranyou\流体域.sldprt'
            assemblyPath = self.parentPath + r'\source\model\zengya\zengya_ranyou\燃油增压泵.sldasm'
            xtPath = self.parentPath + r'\source\model\zengya\zengya_ranyou\燃油.x_t'
            dimension_name = "DS_D1@2"
            spaceclaimScriptPath = self.parentPath + r"\APP\source\journal\zyry\rename.scscript"
            scdocPath = self.parentPath + r'\source\model\zengya\zengya_ranyou\zyry.scdoc'
        elif baseModel == "加力燃油泵滑油端":
            modelPath = self.parentPath + r'\source\model\jiali\jiali_huayou\liutiyu.sldprt'
            assemblyPath = self.parentPath + r'\source\model\jiali\jiali_huayou\0.7.sldasm'
            xtPath = self.parentPath + r'\source\model\jiali\jiali_huayou\0.7.x_t'
            dimension_name = "DS_D1@2"
            spaceclaimScriptPath = self.parentPath + r"\APP\source\journal\jlhy\rename.scscript"
            scdocPath = self.parentPath + r'\source\model\jiali\jiali_huayou\jialihuayou.scdoc'
        elif baseModel == "加力燃油泵燃油端":
            modelPath = self.parentPath + r'\source\model\jiali\jiali_ranyou\燃油流体域.sldprt'
            assemblyPath = self.parentPath + r'\source\model\jiali\jiali_ranyou\ranyouduan.sldasm'
            xtPath = self.parentPath + r'\source\model\jiali\jiali_ranyou\ranyou.x_t'
            dimension_name = "D1@2"
            spaceclaimScriptPath = self.parentPath + r"\APP\source\journal\jlry\rename.scscript"
            scdocPath = self.parentPath + r'\source\model\jiali\jiali_ranyou\ranyou.scdoc'
        else:
            tkinter.messagebox.showerror("错误", "未选择有效的模型类型")
            return
        
        swApp = win32com.client.Dispatch("SldWorks.Application")
        swApp.CommandInProgress = True
        swApp.Visible = False
        
        print(f"正在打开零件: {modelPath}")
        swModel = swApp.OpenDoc(modelPath, 1)
        dimension = swModel.Parameter(dimension_name)
        dimension.Value = geometry_value
        # swModel.EditRebuild3()
        swModel.SaveAs(modelPath)
        print(f"几何参数修改成功！设定为{geometry_value}")
        
        print(f"保存装配体: {assemblyPath}")
        swAssembly = swApp.OpenDoc(assemblyPath, 2)
        swAssembly.SaveAs(xtPath)
        swApp.CloseAllDocuments(True)
        swApp.ExitApp()
        
        # spaceclaim生成scdoc文件
        print(self.spaceclaim_path)
        print(spaceclaimScriptPath)
        subprocess.Popen([
            self.spaceclaim_path,
            f"/RunScript={spaceclaimScriptPath}",
            xtPath,
            scdocPath
        ])
        print("SpaceClaim已启动进行模型处理")

    
    def runMeshJournal(self):
        """运行网格生成脚本并启动Fluent网格生成过程。

        根据用户选择的基本模型类型，配置对应的journal文件和SpaceClaim文档路径，
        修改journal文件中的模型路径，然后启动Fluent Meshing进行网格生成。

        Raises:
            FileNotFoundError: 如果指定的journal文件或SCDOC文件不存在
            Exception: 如果journal文件修改或Fluent启动过程中出现错误

        Note:
            需要实例中包含以下属性：
            - self.userDefineToRead: 用户定义的模型选择列表
            - self.parentPath: 项目根目录路径
            - self.fluent_path: Fluent可执行文件路径
        """
        print("正在运行网格生成脚本...")
        baseModel = self.userDefineToRead[0].get()
        print(f"当前基本模型是: {baseModel}")
        if baseModel == "燃油泵增压滑油端":
            meshJournalPath = self.parentPath + "\APP\source\\journal\\zyhy\\meshing.jou"
            scdocPath = self.parentPath + r'\source\model\zengya\zengya_huayou\huayou.scdoc'
        elif baseModel == "燃油增压泵燃油端":
            meshJournalPath = self.parentPath + "\APP\source\\journal\\zyry\\meshing.jou"
            scdocPath = self.parentPath + r'\source\model\zengya\zengya_ranyou\zyry.scdoc'
        elif baseModel == "加力燃油泵滑油端":
            meshJournalPath = self.parentPath + "\APP\source\\journal\\jlhy\\meshing.jou"
            scdocPath = self.parentPath + r'\source\model\jiali\jiali_huayou\jialihuayou.scdoc'
        elif baseModel == "加力燃油泵燃油端":
            meshJournalPath = self.parentPath + "\APP\source\\journal\\jlry\\meshing.jou"
            scdocPath = self.parentPath + r'\source\model\jiali\jiali_ranyou\ranyou.scdoc'
        else:
            tkinter.messagebox.showerror("错误", "未选择有效的模型类型")
            return
        
        print(f"正在处理网格生成脚本: {meshJournalPath}")
        print(f"SpaceClaim文档路径: {scdocPath}")
        
        # 读取journal文件内容
        with open(meshJournalPath, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        for i, line in enumerate(lines):
            if '(cx-gui-do cx-set-file-dialog-entries "Select File"' in line:
                lines[i] = f"(cx-gui-do cx-set-file-dialog-entries \"Select File\" '( \"{scdocPath}\") \"Ansys CAD Formats (*.pmdb *.scdoc *.agdb )\")\n"
                print("修改完成")
                break
        with open(meshJournalPath, 'w', encoding='utf-8') as file:
            file.writelines(lines)
        print("Journal文件参数修改完成！")
        
        mesh_command = [
            self.fluent_path,
            "3ddp",
            "-meshing",
            "-i", meshJournalPath
        ]
        subprocess.Popen(mesh_command)
        print("Fluent网格生成已启动")
    
    def getVariablesAndRunSolution(self):
        """获取配置变量并启动Fluent求解过程。
    
        本方法执行以下操作：
        1. 从UI变量读取基础模型选择和迭代次数
        2. 获取并显示所有当前属性值
        3. 根据选择的基础模型修改日志文件
        4. 使用适当的日志文件启动Fluent求解器

        方法支持四种不同的泵配置类型：
        - 燃油泵增压滑油端
        - 燃油增压泵燃油端
        - 加力燃油泵滑油端
        - 加力燃油泵燃油端

        Raises:
            FileNotFoundError: 当指定的日志文件路径不存在时抛出
            ValueError: 当选择了无法识别的基础模型时抛出
        """
        baseModel = self.userDefineToRead[0].get()
        iteration = self.iteration_var.get()
        print(f'基本模型是：{baseModel}, 迭代次数: {iteration}')
        
        # 获取所有属性值
        properties = self.get_property_values()
        print("当前属性设置:")
        for key, value in properties.items():
            print(f"{key}: {value}")
            
        if baseModel == "燃油泵增压滑油端":
            self.modifyZyhyParameterToJournal()
            solutionJournalPath = self.parentPath + '\APP\source\\journal\\zyhy\\solution.jou'
        elif baseModel == "燃油增压泵燃油端":
            self.modifyZyryParameterToJournal()
            solutionJournalPath = self.parentPath + '\APP\source\\journal\\zyry\\solution.jou'
        elif baseModel == "加力燃油泵滑油端":
            self.modifyJlhyParameterToJournal()
            solutionJournalPath = self.parentPath + '\APP\source\\journal\\jlhy\\solution.jou'
        elif baseModel == "加力燃油泵燃油端":
            self.modifyJlryParameterToJournal()
            solutionJournalPath = self.parentPath + '\APP\source\\journal\\jlry\\solution.jou'
        
        # 启动求解过程
        solution_command = [
            self.fluent_path,
            "3ddp",
            "-solution",
            "-i", solutionJournalPath
        ]
        subprocess.Popen(solution_command)
        print("Fluent求解器已启动")
        
    def modifyZyhyParameterToJournal(self):
        """替换journal文件中的仿真参数。

        本函数读取Fluent journal模板文件，并根据GUI中的属性设置和用户输入，
        动态替换journal文件中的多个仿真参数，包括：
        - 网格文件路径
        - 迭代次数设置
        - 物理模型参数（VOF表面张力、能量方程）
        - 材料属性（燃油、cr18、m298k）
        - 边界条件（f-wall、z-wall、outlet、inlet）
        - 动画设置（记录间隔、存储目录）

        异常处理：
            捕获并处理文件操作可能引发的异常，通过GUI显示错误信息。

        Raises:
            IOError: 当journal文件无法读取或写入时引发
            Exception: 其他未预期的异常
        """
        
        # 获取属性值
        properties = self.get_property_values()
        
        # 获取迭代次数
        iteration = self.iteration_var.get()
        
        # 文件路径
        journal_path = os.path.join(self.parentPath, r"APP\source\journal\zyhy\solution.jou")
        
        try:
            # 读取journal文件内容
            with open(journal_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                
            # 替换mesh文件路径
            meshPath = os.path.join(self.parentPath, r"source\model\zengya\zengya_huayou\huayou.msh.h5")
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-file-dialog-entries "Select File"' in line:
                    lines[i] = f"(cx-gui-do cx-set-file-dialog-entries \"Select File\" '( \"{meshPath}\") \"CFF Mesh Files (*.msh.h5 )\")\n"
                    break
            
            # 1. 替换迭代次数
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)"' in line:
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)" {iteration})\n'
    
            
            # 2. 添加VOF表面张力系数设置
            surface_tension = properties.get('VOF表面张力系数(N/m)', '0.072')
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141"' in line:
                    lines[i] = f'(cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141" \'( {surface_tension}))\n'
                    break
            
            # 能量方程替换
            energy_equation = properties.get('能量方程', 'y')
            for i, line in enumerate(lines):
                if '/define/models/energy' in line:
                    if energy_equation.lower() == 'y':
                        # 如果能量方程是开启状态，替换为开启
                        lines[i] = '/define/models/energy y n n n y\n'
                        break
                    else:
                        # 如果能量方程是关闭状态，替换为关闭
                        lines[i] = '/define/models/energy n\n'
                        break
            
            
            # 3. 替换燃油材料属性
            ranyou_density = properties.get('燃油密度(kg/m^3)', '971.23')
            ranyou_cp = properties.get('燃油比热容(J/kgK)', '1940')
            ranyou_conductivity = properties.get('燃油热导率(W/mK)', '0.1524')
            ranyou_viscosity = properties.get('燃油粘度(kg/ms)', '0.009491')
            ranyou_temp = properties.get('燃油参考温度(C)', '80')
            ranyou_fenziliang = properties.get('燃油分子量(kg/mol)','18.0152')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create water-liquid' in line:
                    lines[i] = f'/define/materials change-create water-liquid ranyou y constant {ranyou_density} y constant {ranyou_cp} y constant {ranyou_conductivity} y constant {ranyou_viscosity} y {ranyou_fenziliang} n y {ranyou_temp} n n y\n'
                    break
            
            # 4. 替换cr18材料属性
            cr18_density = properties.get('cr18密度(kg/m^3)', '7700')
            cr18_cp = properties.get('cr18比热容(J/kgK)', '480')
            cr18_conductivity = properties.get('cr18热导率(W/mK)', '29.3')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create steel' in line:
                    lines[i] = f'/define/materials change-create steel cr18 y constant {cr18_density} y constant {cr18_cp} y constant {cr18_conductivity} y\n'
                    break
            
            # 5. 替换m298k材料属性
            m298k_density = properties.get('m298k密度(kg/m^3)', '3080')
            m298k_cp = properties.get('m298k比热容(J/kgK)', '710')
            m298k_conductivity = properties.get('m298k热导率(W/mK)', '140')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create aluminum' in line:
                    lines[i] = f'/define/materials change-create aluminum m298k y constant {m298k_density} y constant {m298k_cp} y constant {m298k_conductivity} y\n'
                    break
            
            # 6. 替换f-wall边界条件
            fwall_temp = properties.get('f-wall温度(C)', '26.85')
            fwall_thickness = properties.get('f-wall壁厚度(mm)', '0')
            fwall_heat = properties.get('f-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall f-wall' in line:
                    # 在f-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall f-wall mixture {fwall_thickness} n {fwall_heat} y cr18 n n {fwall_temp} n n n n 1 q\n'
                    break
                
            # 7. 替换z-wall边界条件
            zwall_coeff = properties.get('z-wall传热系数(W/m^2K)', '100')
            zwall_temp = str(properties.get('z-wall自由流温度(C)', '26.85')) 
            zwall_thickness = properties.get('z-wall壁厚度(mm)', '0')
            zwall_heat = properties.get('z-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall z-wall' in line:
                    # 在z-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall z-wall mixture {zwall_thickness} n {zwall_heat} y cr18 n n {zwall_coeff} n {zwall_temp} n n 1 q\n'
                    break
                
            # 8. 替换outlet边界条件
            outlet_radial = 'y' if properties.get('outlet径向平衡压力分布', 'y') == 'y' else 'n'
            outlet_pressure = properties.get('outlet表压(Pa)', '0')
            outlet_temp = properties.get('outlet回流总温(C)', '26.85')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/set pressure-outlet outlet () mixture radial' in line:
                    # 在outlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture radial {outlet_radial} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture gauge-pressure n {outlet_pressure} q\n'
                    lines[i+2] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture t0 n {outlet_temp} q\n'
                    break
                
            # 9. 替换inlet边界条件
            inlet_pressure = properties.get('inlet总表压(Pa)', '100000')
            inlet_supersonic = properties.get('inlet超音速或初始化表压(Pa)', '0')
            inlet_temp = properties.get('inlet总温度(C)', '80')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/pressure-inlet inlet () mixture p0' in line:
                    # 在inlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture p0 n {inlet_pressure} t0 n {inlet_temp} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture supersonic-or-initial-gauge-pressure n {inlet_supersonic} q\n'
                    break
                
            # 10. 替换动画设置
            animation_interval = properties.get('记录间隔(iteration):', '20')
            animation_dir = properties.get('动画存储目录', 'F:/yuri_pyfulent_tkinter/result')
            
            for i, line in enumerate(lines):
                if '"Autosave Case/Data Files ()"' in line:
                    # 替换动画存储目录
                    lines[i] = f'(cx-gui-do cx-set-file-dialog-entries \"Select File\" \'( \"{animation_dir}\") \"Autosave Case/Data Files ()\")\n'
                    break
            
            for i, line in enumerate(lines):
                if 'cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)"' in line:
                    # 替换动画记录间隔
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)" {animation_interval})\n'
                    break

            # 保存修改后的journal文件
            with open(journal_path, 'w', encoding='utf-8') as file:
                file.writelines(lines)
            
            print("Journal文件参数修改完成！")
            
        except Exception as e:
            print(f"修改journal文件时出错: {str(e)}")
            tkinter.messagebox.showerror("错误", f"修改journal文件时出错: {str(e)}")
            
    def modifyZyryParameterToJournal(self):
        """替换journal文件中的仿真参数。

        本函数读取Fluent journal模板文件，并根据GUI中的属性设置和用户输入，
        动态替换journal文件中的多个仿真参数，包括：
        - 网格文件路径
        - 迭代次数设置
        - 物理模型参数（VOF表面张力、能量方程）
        - 材料属性（燃油、cr18、m298k）
        - 边界条件（f-wall、z-wall、outlet、inlet）
        - 动画设置（记录间隔、存储目录）

        异常处理：
            捕获并处理文件操作可能引发的异常，通过GUI显示错误信息。

        Raises:
            IOError: 当journal文件无法读取或写入时引发
            Exception: 其他未预期的异常
        """
        
        # 获取属性值
        properties = self.get_property_values()
        
        # 获取迭代次数
        iteration = self.iteration_var.get()
        
        # 文件路径
        journal_path = os.path.join(self.parentPath, r"APP\source\journal\zyry\solution.jou")
        
        try:
            # 读取journal文件内容
            with open(journal_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                
            # 替换mesh文件路径
            meshPath = os.path.join(self.parentPath, r"source\model\zengya\zengya_ranyou\ranyou.msh.h5")
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-file-dialog-entries "Select File"' in line:
                    lines[i] = f"(cx-gui-do cx-set-file-dialog-entries \"Select File\" '( \"{meshPath}\") \"CFF Mesh Files (*.msh.h5 )\")\n"
                    break
            
            # 1. 替换迭代次数
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)"' in line:
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)" {iteration})\n'
    
            
            # 2. 添加VOF表面张力系数设置
            surface_tension = properties.get('VOF表面张力系数(N/m)', '0.072')
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141"' in line:
                    lines[i] = f'(cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141" \'( {surface_tension}))\n'
                    break
            
            # 能量方程替换
            energy_equation = properties.get('能量方程', 'y')
            for i, line in enumerate(lines):
                if '/define/models/energy' in line:
                    if energy_equation.lower() == 'y':
                        # 如果能量方程是开启状态，替换为开启
                        lines[i] = '/define/models/energy y n n n y\n'
                        break
                    else:
                        # 如果能量方程是关闭状态，替换为关闭
                        lines[i] = '/define/models/energy n\n'
                        break
            
            
            # 3. 替换燃油材料属性
            ranyou_density = properties.get('燃油密度(kg/m^3)', '971.23')
            ranyou_cp = properties.get('燃油比热容(J/kgK)', '1940')
            ranyou_conductivity = properties.get('燃油热导率(W/mK)', '0.1524')
            ranyou_viscosity = properties.get('燃油粘度(kg/ms)', '0.009491')
            ranyou_temp = properties.get('燃油参考温度(C)', '80')
            ranyou_fenziliang = properties.get('燃油分子量(kg/mol)','18.0152')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create water-liquid' in line:
                    lines[i] = f'/define/materials change-create water-liquid ranyou y constant {ranyou_density} y constant {ranyou_cp} y constant {ranyou_conductivity} y constant {ranyou_viscosity} y {ranyou_fenziliang} n y {ranyou_temp} n n y\n'
                    break
            
            # 4. 替换cr18材料属性
            cr18_density = properties.get('cr18密度(kg/m^3)', '7700')
            cr18_cp = properties.get('cr18比热容(J/kgK)', '480')
            cr18_conductivity = properties.get('cr18热导率(W/mK)', '29.3')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create steel' in line:
                    lines[i] = f'/define/materials change-create steel cr18 y constant {cr18_density} y constant {cr18_cp} y constant {cr18_conductivity} y\n'
                    break
            
            # 5. 替换m298k材料属性
            m298k_density = properties.get('m298k密度(kg/m^3)', '3080')
            m298k_cp = properties.get('m298k比热容(J/kgK)', '710')
            m298k_conductivity = properties.get('m298k热导率(W/mK)', '140')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create aluminum' in line:
                    lines[i] = f'/define/materials change-create aluminum m298k y constant {m298k_density} y constant {m298k_cp} y constant {m298k_conductivity} y\n'
                    break
            
            # 6. 替换f-wall边界条件
            fwall_temp = properties.get('f-wall温度(C)', '26.85')
            fwall_thickness = properties.get('f-wall壁厚度(mm)', '0')
            fwall_heat = properties.get('f-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall f-wall' in line:
                    # 在f-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall f-wall mixture {fwall_thickness} n {fwall_heat} y cr18 n n {fwall_temp} n n n n 1 q\n'
                    break
                
            # 7. 替换z-wall边界条件
            zwall_coeff = properties.get('z-wall传热系数(W/m^2K)', '100')
            zwall_temp = str(properties.get('z-wall自由流温度(C)', '26.85')) 
            zwall_thickness = properties.get('z-wall壁厚度(mm)', '0')
            zwall_heat = properties.get('z-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall z-wall' in line:
                    # 在z-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall z-wall mixture {zwall_thickness} n {zwall_heat} y cr18 n n {zwall_coeff} n {zwall_temp} n n 1 q\n'
                    break
                
            # 8. 替换outlet边界条件
            outlet_radial = 'y' if properties.get('outlet径向平衡压力分布', 'y') == 'y' else 'n'
            outlet_pressure = properties.get('outlet表压(Pa)', '0')
            outlet_temp = properties.get('outlet回流总温(C)', '26.85')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/set pressure-outlet outlet () mixture radial' in line:
                    # 在outlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture radial {outlet_radial} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture gauge-pressure n {outlet_pressure} q\n'
                    lines[i+2] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture t0 n {outlet_temp} q\n'
                    break
                
            # 9. 替换inlet边界条件
            inlet_pressure = properties.get('inlet总表压(Pa)', '100000')
            inlet_supersonic = properties.get('inlet超音速或初始化表压(Pa)', '0')
            inlet_temp = properties.get('inlet总温度(C)', '80')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/pressure-inlet inlet () mixture p0' in line:
                    # 在inlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture p0 n {inlet_pressure} t0 n {inlet_temp} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture supersonic-or-initial-gauge-pressure n {inlet_supersonic} q\n'
                    break
                
            # 10. 替换动画设置
            animation_interval = properties.get('记录间隔(iteration):', '20')
            animation_dir = properties.get('动画存储目录', 'F:/yuri_pyfulent_tkinter/result')
            
            for i, line in enumerate(lines):
                if '"Autosave Case/Data Files ()"' in line:
                    # 替换动画存储目录
                    lines[i] = f'(cx-gui-do cx-set-file-dialog-entries \"Select File\" \'( \"{animation_dir}\") \"Autosave Case/Data Files ()\")\n'
                    break
            
            for i, line in enumerate(lines):
                if 'cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)"' in line:
                    # 替换动画记录间隔
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)" {animation_interval})\n'
                    break

            # 保存修改后的journal文件
            with open(journal_path, 'w', encoding='utf-8') as file:
                file.writelines(lines)
            
            print("Journal文件参数修改完成！")
            
        except Exception as e:
            print(f"修改journal文件时出错: {str(e)}")
            tkinter.messagebox.showerror("错误", f"修改journal文件时出错: {str(e)}")
    
    def modifyJlhyParameterToJournal(self):
        """替换journal文件中的仿真参数。

        本函数读取Fluent journal模板文件，并根据GUI中的属性设置和用户输入，
        动态替换journal文件中的多个仿真参数，包括：
        - 网格文件路径
        - 迭代次数设置
        - 物理模型参数（VOF表面张力、能量方程）
        - 材料属性（燃油、cr18、m298k）
        - 边界条件（f-wall、z-wall、outlet、inlet）
        - 动画设置（记录间隔、存储目录）
    
        异常处理：
            捕获并处理文件操作可能引发的异常，通过GUI显示错误信息。
    
        Raises:
            IOError: 当journal文件无法读取或写入时引发
            Exception: 其他未预期的异常
        """
        
        # 获取属性值
        properties = self.get_property_values()
        
        # 获取迭代次数
        iteration = self.iteration_var.get()
        
        # 文件路径
        journal_path = os.path.join(self.parentPath, r"APP\source\journal\jlhy\solution.jou")
        
        try:
            # 读取journal文件内容
            with open(journal_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                
            # 替换mesh文件路径
            meshPath = os.path.join(self.parentPath, r"source\model\jiali\jiali_huayou\huayou.msh.h5")
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-file-dialog-entries "Select File"' in line:
                    lines[i] = f"(cx-gui-do cx-set-file-dialog-entries \"Select File\" '( \"{meshPath}\") \"CFF Mesh Files (*.msh.h5 )\")\n"
                    break
            
            # 1. 替换迭代次数
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)"' in line:
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)" {iteration})\n'
    
            
            # 2. 添加VOF表面张力系数设置
            surface_tension = properties.get('VOF表面张力系数(N/m)', '0.072')
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141"' in line:
                    lines[i] = f'(cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141" \'( {surface_tension}))\n'
                    break
            
            # 能量方程替换
            energy_equation = properties.get('能量方程', 'y')
            for i, line in enumerate(lines):
                if '/define/models/energy' in line:
                    if energy_equation.lower() == 'y':
                        # 如果能量方程是开启状态，替换为开启
                        lines[i] = '/define/models/energy y n n n y\n'
                        break
                    else:
                        # 如果能量方程是关闭状态，替换为关闭
                        lines[i] = '/define/models/energy n\n'
                        break
            
            
            # 3. 替换燃油材料属性
            ranyou_density = properties.get('燃油密度(kg/m^3)', '971.23')
            ranyou_cp = properties.get('燃油比热容(J/kgK)', '1940')
            ranyou_conductivity = properties.get('燃油热导率(W/mK)', '0.1524')
            ranyou_viscosity = properties.get('燃油粘度(kg/ms)', '0.009491')
            ranyou_temp = properties.get('燃油参考温度(C)', '80')
            ranyou_fenziliang = properties.get('燃油分子量(kg/mol)','18.0152')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create water-liquid' in line:
                    lines[i] = f'/define/materials change-create water-liquid ranyou y constant {ranyou_density} y constant {ranyou_cp} y constant {ranyou_conductivity} y constant {ranyou_viscosity} y {ranyou_fenziliang} n y {ranyou_temp} n n y\n'
                    break
            
            # 4. 替换cr18材料属性
            cr18_density = properties.get('cr18密度(kg/m^3)', '7700')
            cr18_cp = properties.get('cr18比热容(J/kgK)', '480')
            cr18_conductivity = properties.get('cr18热导率(W/mK)', '29.3')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create steel' in line:
                    lines[i] = f'/define/materials change-create steel cr18 y constant {cr18_density} y constant {cr18_cp} y constant {cr18_conductivity} y\n'
                    break
            
            # 5. 替换m298k材料属性
            m298k_density = properties.get('m298k密度(kg/m^3)', '3080')
            m298k_cp = properties.get('m298k比热容(J/kgK)', '710')
            m298k_conductivity = properties.get('m298k热导率(W/mK)', '140')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create aluminum' in line:
                    lines[i] = f'/define/materials change-create aluminum m298k y constant {m298k_density} y constant {m298k_cp} y constant {m298k_conductivity} y\n'
                    break
            
            # 6. 替换f-wall边界条件
            fwall_temp = properties.get('f-wall温度(C)', '26.85')
            fwall_thickness = properties.get('f-wall壁厚度(mm)', '0')
            fwall_heat = properties.get('f-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall f-wall' in line:
                    # 在f-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall f-wall mixture {fwall_thickness} n {fwall_heat} y cr18 n n {fwall_temp} n n n n 1 q\n'
                    break
                
            # 7. 替换z-wall边界条件
            zwall_coeff = properties.get('z-wall传热系数(W/m^2K)', '100')
            zwall_temp = str(properties.get('z-wall自由流温度(C)', '26.85')) 
            zwall_thickness = properties.get('z-wall壁厚度(mm)', '0')
            zwall_heat = properties.get('z-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall z-wall' in line:
                    # 在z-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall z-wall mixture {zwall_thickness} n {zwall_heat} y cr18 n n {zwall_coeff} n {zwall_temp} n n 1 q\n'
                    break
                
            # 8. 替换outlet边界条件
            outlet_radial = 'y' if properties.get('outlet径向平衡压力分布', 'y') == 'y' else 'n'
            outlet_pressure = properties.get('outlet表压(Pa)', '0')
            outlet_temp = properties.get('outlet回流总温(C)', '26.85')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/set pressure-outlet outlet () mixture radial' in line:
                    # 在outlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture radial {outlet_radial} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture gauge-pressure n {outlet_pressure} q\n'
                    lines[i+2] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture t0 n {outlet_temp} q\n'
                    break
                
            # 9. 替换inlet边界条件
            inlet_pressure = properties.get('inlet总表压(Pa)', '100000')
            inlet_supersonic = properties.get('inlet超音速或初始化表压(Pa)', '0')
            inlet_temp = properties.get('inlet总温度(C)', '80')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/pressure-inlet inlet () mixture p0' in line:
                    # 在inlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture p0 n {inlet_pressure} t0 n {inlet_temp} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture supersonic-or-initial-gauge-pressure n {inlet_supersonic} q\n'
                    break
                
            # 10. 替换动画设置
            animation_interval = properties.get('记录间隔(iteration):', '20')
            animation_dir = properties.get('动画存储目录', 'F:/yuri_pyfulent_tkinter/result')
            
            for i, line in enumerate(lines):
                if '"Autosave Case/Data Files ()"' in line:
                    # 替换动画存储目录
                    lines[i] = f'(cx-gui-do cx-set-file-dialog-entries \"Select File\" \'( \"{animation_dir}\") \"Autosave Case/Data Files ()\")\n'
                    break
            
            for i, line in enumerate(lines):
                if 'cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)"' in line:
                    # 替换动画记录间隔
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)" {animation_interval})\n'
                    break

            # 保存修改后的journal文件
            with open(journal_path, 'w', encoding='utf-8') as file:
                file.writelines(lines)
            
            print("Journal文件参数修改完成！")
            
        except Exception as e:
            print(f"修改journal文件时出错: {str(e)}")
            tkinter.messagebox.showerror("错误", f"修改journal文件时出错: {str(e)}")
    
    def modifyJlryParameterToJournal(self):
        """替换journal文件中的仿真参数。

        本函数读取Fluent journal模板文件，并根据GUI中的属性设置和用户输入，
        动态替换journal文件中的多个仿真参数，包括：
        - 网格文件路径
        - 迭代次数设置
        - 物理模型参数（VOF表面张力、能量方程）
        - 材料属性（燃油、cr18、m298k）
        - 边界条件（f-wall、z-wall、outlet、inlet）
        - 动画设置（记录间隔、存储目录）
    
        异常处理：
            捕获并处理文件操作可能引发的异常，通过GUI显示错误信息。
    
        Raises:
            IOError: 当journal文件无法读取或写入时引发
            Exception: 其他未预期的异常
        """
        
        # 获取属性值
        properties = self.get_property_values()
        
        # 获取迭代次数
        iteration = self.iteration_var.get()
        
        # 文件路径
        journal_path = os.path.join(self.parentPath, r"APP\source\journal\jlry\solution.jou")
        
        try:
            # 读取journal文件内容
            with open(journal_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                
            # 替换mesh文件路径
            meshPath = os.path.join(self.parentPath, r"source\model\jiali\jiali_ranyou\ranyou.msh.h5")
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-file-dialog-entries "Select File"' in line:
                    lines[i] = f"(cx-gui-do cx-set-file-dialog-entries \"Select File\" '( \"{meshPath}\") \"CFF Mesh Files (*.msh.h5 )\")\n"
                    break
            
            # 1. 替换迭代次数
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)"' in line:
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Run Calculation*Table1*Table3(Parameters)*Table1*Table1*IntegerEntry1(Number of Iterations)" {iteration})\n'
    
            
            # 2. 添加VOF表面张力系数设置
            surface_tension = properties.get('VOF表面张力系数(N/m)', '0.072')
            for i, line in enumerate(lines):
                if 'cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141"' in line:
                    lines[i] = f'(cx-gui-do cx-set-real-entry-list "Multiphase Model*RealEntry141" \'( {surface_tension}))\n'
                    break
            
            # 能量方程替换
            energy_equation = properties.get('能量方程', 'y')
            for i, line in enumerate(lines):
                if '/define/models/energy' in line:
                    if energy_equation.lower() == 'y':
                        # 如果能量方程是开启状态，替换为开启
                        lines[i] = '/define/models/energy y n n n y\n'
                        break
                    else:
                        # 如果能量方程是关闭状态，替换为关闭
                        lines[i] = '/define/models/energy n\n'
                        break
            
            
            # 3. 替换燃油材料属性
            ranyou_density = properties.get('燃油密度(kg/m^3)', '971.23')
            ranyou_cp = properties.get('燃油比热容(J/kgK)', '1940')
            ranyou_conductivity = properties.get('燃油热导率(W/mK)', '0.1524')
            ranyou_viscosity = properties.get('燃油粘度(kg/ms)', '0.009491')
            ranyou_temp = properties.get('燃油参考温度(C)', '80')
            ranyou_fenziliang = properties.get('燃油分子量(kg/mol)','18.0152')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create water-liquid' in line:
                    lines[i] = f'/define/materials change-create water-liquid ranyou y constant {ranyou_density} y constant {ranyou_cp} y constant {ranyou_conductivity} y constant {ranyou_viscosity} y {ranyou_fenziliang} n y {ranyou_temp} n n y\n'
                    break
            
            # 4. 替换cr18材料属性
            cr18_density = properties.get('cr18密度(kg/m^3)', '7700')
            cr18_cp = properties.get('cr18比热容(J/kgK)', '480')
            cr18_conductivity = properties.get('cr18热导率(W/mK)', '29.3')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create steel' in line:
                    lines[i] = f'/define/materials change-create steel cr18 y constant {cr18_density} y constant {cr18_cp} y constant {cr18_conductivity} y\n'
                    break
            
            # 5. 替换m298k材料属性
            m298k_density = properties.get('m298k密度(kg/m^3)', '3080')
            m298k_cp = properties.get('m298k比热容(J/kgK)', '710')
            m298k_conductivity = properties.get('m298k热导率(W/mK)', '140')
            
            for i, line in enumerate(lines):
                if '/define/materials change-create aluminum' in line:
                    lines[i] = f'/define/materials change-create aluminum m298k y constant {m298k_density} y constant {m298k_cp} y constant {m298k_conductivity} y\n'
                    break
            
            # 6. 替换f-wall边界条件
            fwall_temp = properties.get('f-wall温度(C)', '26.85')
            fwall_thickness = properties.get('f-wall壁厚度(mm)', '0')
            fwall_heat = properties.get('f-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall f-wall' in line:
                    # 在f-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall f-wall mixture {fwall_thickness} n {fwall_heat} y cr18 n n {fwall_temp} n n n n 1 q\n'
                    break
                
            # 7. 替换z-wall边界条件
            zwall_coeff = properties.get('z-wall传热系数(W/m^2K)', '100')
            zwall_temp = str(properties.get('z-wall自由流温度(C)', '26.85')) 
            zwall_thickness = properties.get('z-wall壁厚度(mm)', '0')
            zwall_heat = properties.get('z-wall发热率(W/m^3)', '0')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions wall z-wall' in line:
                    # 在z-wall边界条件设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions wall z-wall mixture {zwall_thickness} n {zwall_heat} y cr18 n n {zwall_coeff} n {zwall_temp} n n 1 q\n'
                    break
                
            # 8. 替换outlet边界条件
            outlet_radial = 'y' if properties.get('outlet径向平衡压力分布', 'y') == 'y' else 'n'
            outlet_pressure = properties.get('outlet表压(Pa)', '0')
            outlet_temp = properties.get('outlet回流总温(C)', '26.85')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/set pressure-outlet outlet () mixture radial' in line:
                    # 在outlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture radial {outlet_radial} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture gauge-pressure n {outlet_pressure} q\n'
                    lines[i+2] = f'/define/boundary-conditions/set pressure-outlet outlet () mixture t0 n {outlet_temp} q\n'
                    break
                
            # 9. 替换inlet边界条件
            inlet_pressure = properties.get('inlet总表压(Pa)', '100000')
            inlet_supersonic = properties.get('inlet超音速或初始化表压(Pa)', '0')
            inlet_temp = properties.get('inlet总温度(C)', '80')
            
            for i, line in enumerate(lines):
                if '/define/boundary-conditions/pressure-inlet inlet () mixture p0' in line:
                    # 在inlet设置后添加TUI命令
                    lines[i] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture p0 n {inlet_pressure} t0 n {inlet_temp} q\n'
                    lines[i+1] = f'/define/boundary-conditions/set pressure-inlet inlet () mixture supersonic-or-initial-gauge-pressure n {inlet_supersonic} q\n'
                    break
                
            # 10. 替换动画设置
            animation_interval = properties.get('记录间隔(iteration):', '20')
            animation_dir = properties.get('动画存储目录', 'F:/yuri_pyfulent_tkinter/result')
            
            for i, line in enumerate(lines):
                if '"Autosave Case/Data Files ()"' in line:
                    # 替换动画存储目录
                    lines[i] = f'(cx-gui-do cx-set-file-dialog-entries \"Select File\" \'( \"{animation_dir}\") \"Autosave Case/Data Files ()\")\n'
                    break
            
            for i, line in enumerate(lines):
                if 'cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)"' in line:
                    # 替换动画记录间隔
                    lines[i] = f'(cx-gui-do cx-set-integer-entry "Animation Definition*Table2*IntegerEntry1(Record after every)" {animation_interval})\n'
                    break

            # 保存修改后的journal文件
            with open(journal_path, 'w', encoding='utf-8') as file:
                file.writelines(lines)
            
            print("Journal文件参数修改完成！")
             
        except Exception as e:
            print(f"修改journal文件时出错: {str(e)}")
            tkinter.messagebox.showerror("错误", f"修改journal文件时出错: {str(e)}")   
            