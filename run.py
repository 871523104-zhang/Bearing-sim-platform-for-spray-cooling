import tkinter
from query import QueryWindow
from cal import CalWindow
from rebianxing import RBXWindow
from minganxing import Minganxing_window


class MainApplication:
    """ 主应用程序窗口 """
    
    def __init__(self, master):
        """ 初始化主应用程序 
        Args:
            master: 主窗口对象
            query_win: 查询窗口对象
            minganxing_win: 参数敏感性窗口对象
            cal_win: 流体传热计算窗口对象
            images: 存储页面图片
        
        """
        self.master = master
        # 创建查询窗口实例
        self.query_win = QueryWindow(master)
        self.minganxing_win = Minganxing_window(master)
        self.cal_win = CalWindow(master)
        self.rebianxing_win = RBXWindow(master)
        self.images = {}
        
        # 主界面控件
        try:
            self.images['titleMaster'] = tkinter.PhotoImage(file='source\\img\\title1.png')
            title_label = tkinter.Label(master, image=self.images['titleMaster'])
            title_label.grid(row=0, column=0, columnspan=2)
        except Exception as e:
            print(f"图片加载失败: {e}")
            title_label = tkinter.Label(master, text="机械密封装置仿真APP", font=("Arial", 16))
            title_label.grid(row=0, column=0, columnspan=2)
        
        query_open_button = tkinter.Button(master, text='结果查询', width=30, height=3, font=40, command=self.query_win.open)
        query_open_button.grid(row=1, column=0)
        cal_open_button = tkinter.Button(master, text='流体传热仿真', width=30, height=3, font=40, command=self.cal_win.open)
        cal_open_button.grid(row=1, column=1)
        rebianxing_open_button = tkinter.Button(master, text='热变形仿真', width=30, height=3, font=40, command=self.rebianxing_win.open)
        rebianxing_open_button.grid(row=2, column=0)
        minganxing_open_button = tkinter.Button(master, text='参数敏感性及参数优化仿真', width=30, height=3, font=40, command=self.minganxing_win.open)
        minganxing_open_button.grid(row=2, column=1)
        
        
        # 注册主窗口关闭事件
        master.protocol("WM_DELETE_WINDOW", self.on_closing)

    def on_closing(self):
        '''主窗口关闭时清理任务'''
        # 确保查询窗口已经关闭
        if hasattr(self, 'query_win'):
            self.query_win.close()
        if hasattr(self, 'cal_win'):
            self.cal_win.close()
        if hasattr(self, 'minganxing_win'):
            self.minganxing_win.close()
        if hasattr(self, 'rebianxing_win'):
            self.rebianxing_win.close()
        self.master.destroy()


if __name__ == '__main__':
    master = tkinter.Tk()
    master.title('机械密封装置仿真APP')
    master.geometry('525x300')
    master.resizable(False, False)
    app = MainApplication(master)
    master.mainloop()





