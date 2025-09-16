import os
import time
import tkinter
import tkinter.filedialog as filedialog
import tkinter.messagebox
import tkinter.ttk
import subprocess
from attributes import *
import configparser

class CalWindow:
    """计算窗口类，用于配置和运行机械密封装置的流体传热仿真计算。
    
    该类负责创建和管理计算窗口，包含四个不同的计算框架，每个框架对应
    不同类型的机械密封装置参数配置，以及文件计算功能。
    
    Attributes:
        master: 父窗口对象。
        subwindow: 计算子窗口对象。
        images: 存储图片引用的字典，避免垃圾回收。
        combo_vars: 存储下拉框变量的字典。
        entries: 存储输入框变量的字典。
        fluent_path: Fluent软件的可执行文件路径。
        parentPath: 项目父目录路径。
        title: 四个模型框架的标题列表。
        rh_dict: 增压泵滑油端参数选项字典。
        rr_dict: 增压泵燃油端参数选项字典。
        jh_dict: 加力泵滑油端参数选项字典。
        jr_dict: 加力泵燃油端参数选项字典。
        ddict: 所有参数选项字典的列表。
        rhmodel: 增压泵滑油端模型映射字典。
        rrmodel: 增压泵燃油端模型映射字典。
        jhmodel: 加力泵滑油端模型映射字典。
        jrmodel: 加力泵燃油端模型映射字典。
        model_dicts: 所有模型映射字典的列表。
    """
    
    def __init__(self, master):
        """初始化计算窗口。
        
        Args:
            master: 父窗口对象。
        """
        
        self.master = master
        self.subwindow = None
        self.images = {}
        self.combo_vars = {}
        self.entries = {}
        self.parentPath = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
        
        config = configparser.ConfigParser()
        config.read('ansys_paths.ini')
        self.fluent_path = config.get('PATHS', 'fluent')
        
        # 模型数据
        self.title = ['燃油增压泵滑油端', '燃油增压泵燃油端', '加力燃油泵滑油端', '加力燃油泵燃油端']
        self.rh_dict = {'入口流速':('0.1MPa', '0.3MPa', '0.5MPa'),
               '转速':('6630rpm', '8565rpm', '9210rpm'),
               '织构':('无织构', '激光脸'),
               '节流环间隙':('无节流环', '0.3mm', '0.5mm', '1mm'),
               '喷淋管径':('0.5mm', '0.6mm', '0.7mm'),
               '喷淋角度':('38°', '35°', '41°'),
               '喷淋管数':('1', '2')}
        self.rr_dict = {'入口流速':('0.1MPa', '0.2MPa', '0.3MPa'),
               '转速':('6630rpm', '8565rpm', '9210rpm'),
               '织构':('无织构', '人字槽', '螺旋槽'),
               '出口直径':('2mm', '3mm')}
        self.jh_dict = {'入口流速':('0.25MPa', '0.3MPa', '0.35MPa'),
               '转速':('18835rpm', '21255rpm', '22600rpm', '23950rpm', '25560rpm', '26906rpm'),
               '入口管径':('0.7mm', '0.8mm'),
               '织构':('无织构', '激光脸(改)'),
               '喷淋角度':('14.5°', '11.5°', '17.5°')}
        self.jr_dict = {'入口流速':('41.4m/s', '49.89m/s'),
               '转速':('18835rpm', '21255rpm', '22600rpm', '23950rpm', '25560rpm', '26906rpm'),
               '织构':('无织构', '新槽型'),
               '进口管径':('1mm')}
        self.ddict = [self.rh_dict, self.rr_dict, self.jh_dict, self.jr_dict]
        
        # 模型映射字典
        self.rhmodel = {
            ('6630rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):1,
            ('8565rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):2,
            ('9210rpm', '无织构', '无节流环', '0.5mm', '38°', '1'):3,
            ('6630rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):10,
            ('8565rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):11,
            ('9210rpm', '激光脸', '无节流环', '0.5mm', '38°', '1'):12,
            ('6630rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):19,
            ('8565rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):20,
            ('9210rpm', '无织构', '0.3mm', '0.5mm', '38°', '1'):21,
            ('6630rpm', '无织构', '0.5mm', '0.5mm', '38°', '1'):28,
            ('8565rpm', '无织构', '0.5mm', '0.5mm', '38°', '1'):29,
            ('9210rpm', '无织构', '0.5mm', '0.5mm', '38°', '1'):30,
            ('6630rpm', '无织构', '1mm', '0.5mm', '38°', '1'):37,
            ('8565rpm', '无织构', '1mm', '0.5mm', '38°', '1'):38,
            ('9210rpm', '无织构', '1mm', '0.5mm', '38°', '1'):39,
            ('6630rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):46,
            ('8565rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):47,
            ('9210rpm', '无织构', '无节流环', '0.6mm', '38°', '1'):48,
            ('6630rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):55,
            ('8565rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):56,
            ('9210rpm', '无织构', '无节流环', '0.7mm', '38°', '1'):57
        }
        self.rrmodel = {
            ('6630rpm', '无织构', '2mm'):1,
            ('8565rpm', '无织构', '2mm'):2,
            ('9210rpm', '无织构', '2mm'):3,
            ('6630rpm', '人字槽', '2mm'):4,
            ('8565rpm', '人字槽', '2mm'):5,
            ('9210rpm', '人字槽', '2mm'):6,
            ('6630rpm', '螺旋槽', '2mm'):7,
            ('8565rpm', '螺旋槽', '2mm'):8,
            ('9210rpm', '螺旋槽', '2mm'):9,
            ('6630rpm', '无织构', '3mm'):10,
            ('8565rpm', '无织构', '3mm'):11,
            ('9210rpm', '无织构', '3mm'):12,
        }
        self.jhmodel = {
            ('18835rpm', '0.7mm', '无织构', '14.5°'):1,
            ('21255rpm', '0.7mm', '无织构', '14.5°'):2,
            ('22600rpm', '0.7mm', '无织构', '14.5°'):3,
            ('23950rpm', '0.7mm', '无织构', '14.5°'):4,
            ('25560rpm', '0.7mm', '无织构', '14.5°'):5,
            ('26906rpm', '0.7mm', '无织构', '14.5°'):6,
            ('18835rpm', '0.7mm', '激光脸(改)', '14.5°'):19,
            ('21255rpm', '0.7mm', '激光脸(改)', '14.5°'):20,
            ('22600rpm', '0.7mm', '激光脸(改)', '14.5°'):21,
            ('23950rpm', '0.7mm', '激光脸(改)', '14.5°'):22,
            ('25560rpm', '0.7mm', '激光脸(改)', '14.5°'):23,
            ('26906rpm', '0.7mm', '激光脸(改)', '14.5°'):24,
            ('18835rpm', '0.8mm', '无织构', '14.5°'):37,
            ('21255rpm', '0.8mm', '无织构', '14.5°'):38,
            ('22600rpm', '0.8mm', '无织构', '14.5°'):39,
            ('23950rpm', '0.8mm', '无织构', '14.5°'):40,
            ('25560rpm', '0.8mm', '无织构', '14.5°'):41,
            ('26906rpm', '0.8mm', '无织构', '14.5°'):42,
            ('26906rpm', '0.7mm', '无织构', '11.5°'):55,
            ('26906rpm', '0.7mm', '无织构', '14.5°'):56,
            ('26906rpm', '0.7mm', '无织构', '17.5°'):57
        }
        self.jrmodel = {
            ('18835rpm', '无织构', '1mm'):1,
            ('21255rpm', '无织构', '1mm'):2,
            ('22600rpm', '无织构', '1mm'):3,
            ('23950rpm', '无织构', '1mm'):4,
            ('25560rpm', '无织构', '1mm'):5,
            ('26906rpm', '无织构', '1mm'):6,
            ('18835rpm', '新槽型', '1mm'):13,
            ('21255rpm', '新槽型', '1mm'):14,
            ('22600rpm', '新槽型', '1mm'):15,
            ('23950rpm', '新槽型', '1mm'):16,
            ('25560rpm', '新槽型', '1mm'):17,
            ('26906rpm', '新槽型', '1mm'):18
        }
        self.model_dicts = [self.rhmodel, self.rrmodel, self.jhmodel, self.jrmodel]

    def open(self):
        """打开计算窗口。
        
        如果窗口已存在则前置显示，否则创建新的计算窗口。
        """
        
        if self.subwindow and self.subwindow.winfo_exists():
            self.subwindow.lift()
            self.subwindow.focus_force()
            return
        else:
            self.subwindow = tkinter.Toplevel(self.master)
            self.subwindow.title('机械密封装置仿真APP:流体传热仿真')
            self.subwindow.geometry('1210x820')
            self.subwindow.resizable(False, False)
            self.subwindow.protocol("WM_DELETE_WINDOW", self.close)
            self.create_widgets()

    def close(self):
        """安全关闭窗口。
        
        销毁所有子控件并清除相关引用。
        """
        
        if self.subwindow:
            for widget in self.subwindow.winfo_children():
                widget.destroy()
            self.subwindow.destroy()
            self.subwindow = None
            self.combo_vars = {}
            self.entries = {}

    def create_widgets(self):
        """创建计算窗口中的组件。
        
        包括标题图片、四个计算框架（每个框架包含参数输入控件和计算按钮）
        以及文件计算框架。
        """
        
        # 设置窗口图片
        try:
            self.images['titleCal'] = tkinter.PhotoImage(file='source\\img\\titleCal.png')
            title_label = tkinter.Label(self.subwindow, image=self.images['titleCal'])
            title_label.grid(row=0, column=0, columnspan=5)
        except Exception:
            tkinter.Label(self.subwindow, text='流体传热仿真标题').grid(row=0, column=0, columnspan=5)

        # 创建四个模型框架
        frames = []
        for i in range(4):
            frame = tkinter.Frame(self.subwindow, **frameAttributes)
            frame.grid_propagate(0)
            if i < 2:
                frame.grid(row=1, column=i)
            else:
                frame.grid(row=2, column=i%2)
            frames.append(frame)

        # 创建文件计算框架
        file_frame = tkinter.Frame(self.subwindow, **drawFrameAttributes)
        file_frame.grid(row=1, column=2, rowspan=2)

        # 为每个模型框架创建控件
        for frame_index in range(4):
            title_label = tkinter.Label(frames[frame_index], text=self.title[frame_index], **titleLabelAttributes)
            title_label.grid(row=0, column=0, columnspan=2)
            row_index = 1
            
            # 存储该框架的控件
            self.entries[frame_index] = {}
            self.combo_vars[frame_index] = {}
            
            for key, values in self.ddict[frame_index].items():
                label = tkinter.Label(frames[frame_index], text=key, pady=6, **frameLabelAttributes)
                label.grid(row=row_index, column=0)
                
                if key == '入口流速':  # 入口流速使用输入框
                    entry_var = tkinter.StringVar()
                    entry = tkinter.Entry(frames[frame_index], width=13, textvariable=entry_var)
                    entry.grid(row=row_index, column=1)
                    entry_var.set('0.00')
                    self.entries[frame_index][key] = entry_var
                else:  # 其他参数使用下拉框
                    combo_var = tkinter.StringVar()
                    combobox = tkinter.ttk.Combobox(frames[frame_index], width=10, textvariable=combo_var)
                    combobox['values'] = values
                    combobox.grid(row=row_index, column=1)
                    combobox.current(0)
                    self.combo_vars[frame_index][key] = combo_var
                
                row_index += 1

            # 迭代次数输入框
            iter_label = tkinter.Label(frames[frame_index], text='迭代次数', **frameLabelAttributes)
            iter_label.grid(row=row_index, column=0)
            iter_var = tkinter.StringVar(value='10')
            iter_entry = tkinter.Entry(frames[frame_index], width=11, textvariable=iter_var)
            iter_entry.grid(row=row_index, column=1)
            self.entries[frame_index]['迭代次数'] = iter_var

            # 运行按钮
            run_button = tkinter.Button(frames[frame_index], text=f'{self.title[frame_index]}\n获取结果', **buttonAttributes,
                                        command=lambda idx=frame_index: self.run_model_calculation(idx))
            run_button.grid(row=row_index+2, column=0, columnspan=2)

        # 创建文件计算控件
        filePathLabel = tkinter.Label(file_frame, text='未选择', **frameLabelAttributes)
        filePathLabel.grid(row=0, column=1, columnspan=3)
        pathSelectButton = tkinter.Button(file_frame, text='选择文件', **buttonAttributes,
                                          command=lambda: self.selectPath(filePathLabel))
        pathSelectButton.grid(row=0, column=0, sticky='w', pady=5)
        
        # 文件计算参数
        components = self.create_file_calculator_ui(file_frame)
        fileRunButton = tkinter.Button(file_frame, text='计算并导出报告', **buttonAttributes, width=25,
                                       command=lambda: self.run_file_calculation(filePathLabel, components))
        fileRunButton.grid(row=2, column=2, columnspan=2, padx=20)

    def create_file_calculator_ui(self, frame):
        """创建文件计算部分的UI。
        
        Args:
            frame: 父框架对象。
            
        Returns:
            list: 包含所有输入组件变量的列表。
        """
        
        components = []
        
        # 模型设置
        modelLabel = tkinter.Label(frame, text='模型:', **titleLabelAttributes)
        modelLabel.grid(row=1, column=0, sticky='w', pady=5)
        
        VOFLabel = tkinter.Label(frame, text='VOF表面张力系数(N/m)', **frameLabelAttributes)
        VOFLabel.grid(row=2, column=0, sticky='w', pady=3)
        varSFCConstant = tkinter.StringVar(value='0.072')
        SFCConstant = tkinter.Entry(frame, width=10, textvariable=varSFCConstant)
        SFCConstant.grid(row=2, column=1, sticky='w', pady=3)
        components.append(varSFCConstant)
        
        energyFunctionLabel = tkinter.Label(frame, text='能量方程:', **frameLabelAttributes)
        energyFunctionLabel.grid(row=3, column=0, sticky='w', pady=3)
        varEnergyFunction = tkinter.StringVar(value='y')
        energyFunctionCombobox = tkinter.ttk.Combobox(frame, values=['y', 'n'], width=8, textvariable=varEnergyFunction)
        energyFunctionCombobox.grid(row=3, column=1, sticky='w', pady=3)
        components.append(varEnergyFunction)
        
        # 边界条件: outlet
        outletLabel = tkinter.Label(frame, text='边界条件:outlet', **titleLabelAttributes)
        outletLabel.grid(row=4, column=0, sticky='w', pady=5)
        
        outletRadialLabel = tkinter.Label(frame, text='径向平衡压力分布:', **frameLabelAttributes)
        outletRadialLabel.grid(row=5, column=0, sticky='w', pady=3)
        varOutletRadial = tkinter.StringVar(value='n')
        outletRadioCombobox = tkinter.ttk.Combobox(frame, values=['y', 'n'], width=8, textvariable=varOutletRadial)
        outletRadioCombobox.grid(row=5, column=1, sticky='w', pady=3)
        components.append(varOutletRadial)
        
        outletGaugePressureLabel = tkinter.Label(frame, text='表压(Pa):', **frameLabelAttributes)
        outletGaugePressureLabel.grid(row=6, column=0, sticky='w', pady=3)
        varOutletGaugePressure = tkinter.StringVar(value='0')
        outletGaugePressure = tkinter.Entry(frame, width=10, textvariable=varOutletGaugePressure)
        outletGaugePressure.grid(row=6, column=1, sticky='w', pady=3)
        components.append(varOutletGaugePressure)
        
        outletT0 = tkinter.Label(frame, text='回流总温(C):', **frameLabelAttributes)
        outletT0.grid(row=7, column=0, sticky='w', pady=3)
        varOutletT0 = tkinter.StringVar(value='30')
        outletT0Entry = tkinter.Entry(frame, width=10, textvariable=varOutletT0)
        outletT0Entry.grid(row=7, column=1, sticky='w', pady=3)
        components.append(varOutletT0)
        
        # 边界条件: inlet
        inletLabel = tkinter.Label(frame, text='边界条件:inlet', **titleLabelAttributes)
        inletLabel.grid(row=8, column=0, sticky='w', pady=5)
        
        inletVelocityLabel = tkinter.Label(frame, text='总表压(Pa):', **frameLabelAttributes)
        inletVelocityLabel.grid(row=9, column=0, sticky='w', pady=3)
        varInletVelocity = tkinter.StringVar(value='9.8')
        inletVelocity = tkinter.Entry(frame, width=10, textvariable=varInletVelocity)
        inletVelocity.grid(row=9, column=1, sticky='w', pady=3)
        components.append(varInletVelocity)
        
        inletSupersonicOrInitialGaugePressureLabel = tkinter.Label(frame, text='超音速或初始化表压(Pa):', **frameLabelAttributes)
        inletSupersonicOrInitialGaugePressureLabel.grid(row=10, column=0, sticky='w', pady=3)
        varInletSupersonicOrInitialGaugePressure = tkinter.StringVar(value='0')
        inletSupersonicOrInitialGaugePressure = tkinter.Entry(frame, width=10, textvariable=varInletSupersonicOrInitialGaugePressure)
        inletSupersonicOrInitialGaugePressure.grid(row=10, column=1, sticky='w', pady=3)
        components.append(varInletSupersonicOrInitialGaugePressure)
        
        inletT0Label = tkinter.Label(frame, text='温度(C):', **frameLabelAttributes)
        inletT0Label.grid(row=11, column=0, sticky='w', pady=3)
        varInletT0 = tkinter.StringVar(value='140')
        inletT0 = tkinter.Entry(frame, width=10, textvariable=varInletT0)
        inletT0.grid(row=11, column=1, sticky='w', pady=3)
        components.append(varInletT0)
        
        # 边界条件: f-moving
        fmovingLabel = tkinter.Label(frame, text='边界条件:f-moving', **titleLabelAttributes)
        fmovingLabel.grid(row=12, column=0, sticky='w', pady=5)
        
        fmovingWallThicknessLabel = tkinter.Label(frame, text='壁厚(mm):', **frameLabelAttributes)
        fmovingWallThicknessLabel.grid(row=13, column=0, sticky='w', pady=3)
        varFmovingWallThickness = tkinter.StringVar(value='0')
        fmovingWallThickness = tkinter.Entry(frame, width=10, textvariable=varFmovingWallThickness)
        fmovingWallThickness.grid(row=13, column=1, sticky='w', pady=3)
        components.append(varFmovingWallThickness)
        
        fmovingHeatGenerationRateLabel = tkinter.Label(frame, text='发热率(W/m^3):', **frameLabelAttributes)
        fmovingHeatGenerationRateLabel.grid(row=14, column=0, sticky='w', pady=3)
        varFmovingHeatGenerationRate = tkinter.StringVar(value='0')
        fmovingHeatGenerationRate = tkinter.Entry(frame, width=10, textvariable=varFmovingHeatGenerationRate)
        fmovingHeatGenerationRate.grid(row=14, column=1, sticky='w', pady=3)
        components.append(varFmovingHeatGenerationRate)
        
        fmovingRotationSpeedLabel = tkinter.Label(frame, text='转速(rev/min):', **frameLabelAttributes)
        fmovingRotationSpeedLabel.grid(row=15, column=0, sticky='w', pady=3)
        varFmovingRotationSpeed = tkinter.StringVar(value='8565')
        fmovingRotationSpeed = tkinter.Entry(frame, width=10, textvariable=varFmovingRotationSpeed)
        fmovingRotationSpeed.grid(row=15, column=1, sticky='w', pady=3)
        components.append(varFmovingRotationSpeed)
        
        fmovingXOriginLabel = tkinter.Label(frame, text='旋转轴原点X(mm):', **frameLabelAttributes)
        fmovingXOriginLabel.grid(row=16, column=0, sticky='w', pady=3)
        varFmovingXOrigin = tkinter.StringVar(value='0')
        fmovingXOrigin = tkinter.Entry(frame, width=10, textvariable=varFmovingXOrigin)
        fmovingXOrigin.grid(row=16, column=1, sticky='w', pady=3)
        components.append(varFmovingXOrigin)
        
        fmovingYOriginLabel = tkinter.Label(frame, text='旋转轴原点Y(mm):', **frameLabelAttributes)
        fmovingYOriginLabel.grid(row=17, column=0, sticky='w', pady=3)
        varFmovingYOrigin = tkinter.StringVar(value='-2.49')
        fmovingYOrigin = tkinter.Entry(frame, width=10, textvariable=varFmovingYOrigin)
        fmovingYOrigin.grid(row=17, column=1, sticky='w', pady=3)
        components.append(varFmovingYOrigin)
        
        fmovingZOriginLabel = tkinter.Label(frame, text='旋转轴原点Z(mm):', **frameLabelAttributes)
        fmovingZOriginLabel.grid(row=18, column=0, sticky='w', pady=3)
        varFmovingZOrigin = tkinter.StringVar(value='51')
        fmovingZOrigin = tkinter.Entry(frame, width=10, textvariable=varFmovingZOrigin)
        fmovingZOrigin.grid(row=18, column=1, sticky='w', pady=3)
        components.append(varFmovingZOrigin)
        
        fmovingXDirectionLabel = tkinter.Label(frame, text='旋转轴X方向:', **frameLabelAttributes)
        fmovingXDirectionLabel.grid(row=19, column=0, sticky='w', pady=3)
        varFmovingXDirection = tkinter.StringVar(value='1')
        fmovingXDirection = tkinter.Entry(frame, width=10, textvariable=varFmovingXDirection)
        fmovingXDirection.grid(row=19, column=1, sticky='w', pady=3)
        components.append(varFmovingXDirection)
        
        fmovingYDirectionLabel = tkinter.Label(frame, text='旋转轴Y方向:', **frameLabelAttributes)
        fmovingYDirectionLabel.grid(row=20, column=0, sticky='w', pady=3)
        varFmovingYDirection = tkinter.StringVar(value='0')
        fmovingYDirection = tkinter.Entry(frame, width=10, textvariable=varFmovingYDirection)
        fmovingYDirection.grid(row=20, column=1, sticky='w', pady=3)
        components.append(varFmovingYDirection)
        
        fmovingZDirectionLabel = tkinter.Label(frame, text='旋转轴Z方向:', **frameLabelAttributes)
        fmovingZDirectionLabel.grid(row=21, column=0, sticky='w', pady=3)
        varFmovingZDirection = tkinter.StringVar(value='0')
        fmovingZDirection = tkinter.Entry(frame, width=10, textvariable=varFmovingZDirection)
        fmovingZDirection.grid(row=21, column=1, sticky='w', pady=3)
        components.append(varFmovingZDirection)
        
        # 迭代次数
        fileIterationLabel = tkinter.Label(frame, text='迭代次数:', **titleLabelAttributes)
        fileIterationLabel.grid(row=1, column=2, sticky='w', pady=10, padx=20)
        varFileIteration = tkinter.StringVar(value='10')
        fileIterationEntry = tkinter.Entry(frame, width=10, textvariable=varFileIteration)
        fileIterationEntry.grid(row=1, column=3, sticky='w', pady=10, padx=20)
        components.append(varFileIteration)
        
        return components

    def selectPath(self, label):
        """选择文件路径。
        
        Args:
            label: 用于显示文件路径的标签对象。
        """
        
        filepath = filedialog.askopenfilename()
        if filepath:
            if filepath[-4:] != '.cas':
                tkinter.messagebox.showwarning('提示', '仅支持.cas文件。')
            else:
                label.config(text=filepath)

    def run_model_calculation(self, frame_index):
        """运行模型计算。
        
        根据用户选择的参数组合，查找对应的模型文件，并启动Fluent进行计算。
        
        Args:
            frame_index: 框架索引，取值范围为0-3，对应不同的机械密封装置类型。
            
        Raises:
            显示警告对话框当参数组合不存在或模型文件不存在时。
        """
        
        # 收集参数
        params = []
        inlet_value = self.entries[frame_index]['入口流速'].get()
        for key in self.ddict[frame_index].keys():
            if key != '入口流速':
                params.append(self.combo_vars[frame_index][key].get())
        params_tuple = tuple(params)
        
        # 获取迭代次数
        iteration = self.entries[frame_index]['迭代次数'].get()
        
        # 查找模型ID
        model_dict = self.model_dicts[frame_index]
        if params_tuple not in model_dict:
            tkinter.messagebox.showwarning('警告', '无模型。')
            return
            
        model_id = model_dict[params_tuple]
        print(f"id是{model_id}")
        
        # 构建CAS文件路径
        cas_path = self.parentPath + f"\source\\fluent\\{frame_index+1}.{model_id}.cas"
        
        if not os.path.exists(cas_path):
            cas_path += ".h5"
            if not os.path.exists(cas_path):
                tkinter.messagebox.showwarning('警告', '可计算文件不存在。')
                return
        

        # 根据模型类型确定边界条件类型
        if frame_index in [0, 2, 3]:  # 速度入口模型
            bc_command = f"/define/boundary-conditions/set/velocity-inlet inlet () mixture vmag no {inlet_value} quit\n"
        else:  # 压力入口模型
            bc_command = f"/define/boundary-conditions/set/pressure-inlet inlet () mixture p0 no {inlet_value} quit\n"
        
        # 创建临时journal文件
        current_time = time.time()
        journal_content = rf"""/file/read-case "{cas_path}"
/define/user-defined/auto-compile-compiled-udfs n
{bc_command}
/solve/initialize/initialize-flow
/solve/iterate {iteration}
/report/simulation-reports/generate-simulation-report report n report{current_time}
/report/simulation-reports/export-simulation-report-as-pdf report{current_time} {self.parentPath}\result\report{current_time}.pdf
"""
        journal_path = f"temp_{frame_index}_{time.time()}.jou"
        with open(journal_path, 'w') as f:
            f.write(journal_content)
        
        # 启动Fluent
        fluent_command = [
            self.fluent_path,
            "3ddp",
            "-i", journal_path
        ]
        subprocess.Popen(fluent_command)
        tkinter.messagebox.showinfo('提示', '计算已启动，请等待完成。')

    def run_file_calculation(self, label, components):
        """运行文件计算。
        
        根据用户选择的CAS文件和配置的参数，启动Fluent进行计算。
        
        Args:
            label: 显示文件路径的标签对象。
            components: 包含所有输入组件变量的列表。
            
        Raises:
            显示警告对话框当未选择CAS文件时。
        """
        
        case_path = label.cget('text')
        iteration = components[-1].get()
        
        if not case_path or case_path == '未选择':
            tkinter.messagebox.showwarning('警告', '请选择CAS文件。')
            return
            
        # 创建临时journal文件
        current_time = time.time()
        if components[1].get() == 'y':
            energy_flag = 'y n n n y'
        else:
            energy_flag = 'n'
        journal_content = rf"""/file/read-case "{case_path}"
/define/user-defined/auto-compile-compiled-udfs n
/define/models/energy {energy_flag}
/define/boundary-conditions/set pressure-outlet outlet () mixture radial {components[2].get()} q
/define/boundary-conditions/set pressure-outlet outlet () mixture gauge-pressure n {components[3].get()} q
/define/boundary-conditions/set pressure-outlet outlet () mixture t0 n {components[4].get()} q
/define/boundary-conditions/set pressure-inlet inlet () mixture p0 n {components[5].get()} t0 n {components[7].get()} q
/define/boundary-conditions/set pressure-inlet inlet () mixture supersonic-or-initial-gauge-pressure n {components[6].get()} q
/define/boundary-conditions wall f-moving mixture {components[8].get()} n {components[9].get()} n n n n n n y n n {components[10].get()} {components[11].get()} {components[12].get()} {components[13].get()} {components[14].get()} {components[15].get()} {components[16].get()} n 1
/solve/initialize/initialize-flow
/solve/iterate {iteration}
/report/simulation-reports/generate-simulation-report report n report{current_time}
/report/simulation-reports/export-simulation-report-as-pdf report{current_time} {self.parentPath}\result\report{current_time}.pdf
"""
        journal_path = f"temp_file_{time.time()}.jou"
        with open(journal_path, 'w') as f:
            f.write(journal_content)
        
        # 启动Fluent
        fluent_command = [
            self.fluent_path,
            "3ddp",
            "-i", journal_path
        ]
        subprocess.Popen(fluent_command)
        tkinter.messagebox.showinfo('提示', '计算已启动，请等待完成。')