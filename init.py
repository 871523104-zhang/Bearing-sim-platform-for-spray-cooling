import tkinter as tk
from tkinter import filedialog, messagebox
import os
import configparser

class PathConfigurator:
    def __init__(self, root):
        self.root = root
        self.root.title("ANSYS 路径配置工具")
        self.root.geometry("600x350")
        self.root.resizable(False, False)
        
        # 加载图标（可选）
        try:
            self.root.iconbitmap("config_icon.ico")
        except:
            pass
        
        # 创建配置对象
        self.config = configparser.ConfigParser()
        self.config_file = "ansys_paths.ini"
        
        # 创建主框架
        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = tk.Label(
            main_frame, 
            text="ANSYS 软件路径配置",
            font=("Arial", 16, "bold"),
            pady=10
        )
        title_label.pack()
        
        # SpaceClaim 路径部分
        spaceclaim_frame = tk.LabelFrame(main_frame, text="SpaceClaim 路径", padx=10, pady=10)
        spaceclaim_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.spaceclaim_var = tk.StringVar()
        sc_entry = tk.Entry(
            spaceclaim_frame, 
            textvariable=self.spaceclaim_var,
            width=50,
            font=("Arial", 10)
        )
        sc_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        sc_browse_btn = tk.Button(
            spaceclaim_frame,
            text="浏览...",
            command=self.browse_spaceclaim,
            width=10
        )
        sc_browse_btn.pack(side=tk.LEFT)
        
        # Fluent 路径部分
        fluent_frame = tk.LabelFrame(main_frame, text="Fluent 路径", padx=10, pady=10)
        fluent_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.fluent_var = tk.StringVar()
        fluent_entry = tk.Entry(
            fluent_frame, 
            textvariable=self.fluent_var,
            width=50,
            font=("Arial", 10)
        )
        fluent_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        fluent_browse_btn = tk.Button(
            fluent_frame,
            text="浏览...",
            command=self.browse_fluent,
            width=10
        )
        fluent_browse_btn.pack(side=tk.LEFT)
        
        # 按钮框架
        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=20)
        
        # 保存按钮
        save_btn = tk.Button(
            button_frame,
            text="保存配置",
            command=self.save_config,
            width=15,
            height=2,
            bg="#4CAF50",
            fg="white"
        )
        save_btn.pack(side=tk.LEFT, padx=10)
        
        # 加载按钮
        load_btn = tk.Button(
            button_frame,
            text="加载配置",
            command=self.load_config,
            width=15,
            height=2,
            bg="#2196F3",
            fg="white"
        )
        load_btn.pack(side=tk.LEFT, padx=10)
        
        # 退出按钮
        exit_btn = tk.Button(
            button_frame,
            text="退出",
            command=root.quit,
            width=15,
            height=2,
            bg="#F44336",
            fg="white"
        )
        exit_btn.pack(side=tk.LEFT, padx=10)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = tk.Label(
            root, 
            textvariable=self.status_var,
            bd=1, 
            relief=tk.SUNKEN, 
            anchor=tk.W,
            padx=10
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # 尝试加载现有配置
        self.load_config(silent=True)

    def browse_spaceclaim(self):
        """浏览选择 SpaceClaim.exe 文件"""
        initial_dir = os.path.dirname(self.spaceclaim_var.get()) if self.spaceclaim_var.get() else "C:\\"
        
        file_path = filedialog.askopenfilename(
            title="选择 SpaceClaim 可执行文件",
            initialdir=initial_dir,
            filetypes=[
                ("可执行文件", "*.exe"),
                ("所有文件", "*.*")
            ]
        )
        
        if file_path:
            if "spaceclaim" in file_path.lower() or "scdm" in file_path.lower():
                self.spaceclaim_var.set(file_path)
                self.status_var.set(f"已选择: {os.path.basename(file_path)}")
            else:
                messagebox.showwarning("警告", "选择的文件可能不是 SpaceClaim 可执行文件")

    def browse_fluent(self):
        """浏览选择 Fluent.exe 文件"""
        initial_dir = os.path.dirname(self.fluent_var.get()) if self.fluent_var.get() else "C:\\"
        
        file_path = filedialog.askopenfilename(
            title="选择 Fluent 可执行文件",
            initialdir=initial_dir,
            filetypes=[
                ("可执行文件", "*.exe"),
                ("所有文件", "*.*")
            ]
        )
        
        if file_path:
            if "fluent" in file_path.lower():
                self.fluent_var.set(file_path)
                self.status_var.set(f"已选择: {os.path.basename(file_path)}")
            else:
                messagebox.showwarning("警告", "选择的文件可能不是 Fluent 可执行文件")

    def validate_paths(self):
        """验证路径是否有效"""
        errors = []
        
        # 验证 SpaceClaim 路径
        sc_path = self.spaceclaim_var.get()
        if sc_path:
            if not os.path.isfile(sc_path):
                errors.append("SpaceClaim 路径无效或文件不存在")
            elif not ("spaceclaim.exe" in sc_path.lower() or "scdm.exe" in sc_path.lower()):
                errors.append("SpaceClaim 路径未指向有效的可执行文件")
        
        # 验证 Fluent 路径
        fluent_path = self.fluent_var.get()
        if fluent_path:
            if not os.path.isfile(fluent_path):
                errors.append("Fluent 路径无效或文件不存在")
            elif "fluent.exe" not in fluent_path.lower():
                errors.append("Fluent 路径未指向有效的可执行文件")
        
        return errors

    def save_config(self):
        """保存配置到文件"""
        # 验证路径
        errors = self.validate_paths()
        if errors:
            messagebox.showerror("配置错误", "\n".join(errors))
            return
        
        # 创建配置文件
        self.config["PATHS"] = {
            "SpaceClaim": self.spaceclaim_var.get(),
            "Fluent": self.fluent_var.get()
        }
        
        try:
            with open(self.config_file, "w") as configfile:
                self.config.write(configfile)
            
            self.status_var.set("配置已成功保存！")
            messagebox.showinfo("成功", "路径配置已保存到 ansys_paths.ini")
        except Exception as e:
            messagebox.showerror("保存错误", f"保存配置时出错:\n{str(e)}")

    def load_config(self, silent=False):
        """从文件加载配置"""
        try:
            if os.path.exists(self.config_file):
                self.config.read(self.config_file)
                
                sc_path = self.config.get("PATHS", "SpaceClaim", fallback="")
                fluent_path = self.config.get("PATHS", "Fluent", fallback="")
                
                self.spaceclaim_var.set(sc_path)
                self.fluent_var.set(fluent_path)
                
                if not silent:
                    self.status_var.set("配置已加载")
                    messagebox.showinfo("成功", "路径配置已从文件加载")
                else:
                    self.status_var.set("找到并加载了现有配置")
            elif not silent:
                messagebox.showinfo("信息", "未找到配置文件")
        except Exception as e:
            if not silent:
                messagebox.showerror("加载错误", f"加载配置时出错:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PathConfigurator(root)
    root.mainloop()