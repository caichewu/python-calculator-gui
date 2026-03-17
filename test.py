# 暗黑荧光绿增强版计算器 - 含平方/开方/百分比/退格
import tkinter as tk
from tkinter import messagebox
import math  # 用于开方计算

# 主窗口设置（暗黑荧光绿主题）
root = tk.Tk()
root.title("暗黑荧光绿增强版计算器")
root.geometry("480x550")  # 加宽加高适配新按钮
root.resizable(False, False)
root.configure(bg="#0a0a0a")  # 极致黑背景

# 显示结果的输入框（荧光绿文字+黑底）
result_var = tk.StringVar()
result_entry = tk.Entry(
    root, 
    textvariable=result_var,
    font=("微软雅黑", 28, "bold"),  # 超大加粗字体
    justify="right",
    bg="#0a0a0a",      # 窗口同色背景
    fg="#39ff14",      # 荧光绿文字
    bd=0,              # 去掉边框
    relief="flat",
    insertbackground="#39ff14"  # 光标也设为荧光绿
)
result_entry.pack(pady=35, padx=30, fill="x")

# 按钮点击事件（新增平方/开方/百分比/退格）
def click_btn(text):
    current_text = result_var.get()
    
    if text == "C":
        # 清空
        result_var.set("")
    elif text == "←":
        # 退格：删除最后一个字符
        if current_text:
            result_var.set(current_text[:-1])
    elif text == "x²":
        # 平方：计算当前数值的平方
        try:
            num = float(current_text)
            result = num **2
            result_var.set(f"{result:.2f}" if isinstance(result, float) else str(result))
        except:
            messagebox.showerror("错误", "请先输入有效数字！")
    elif text == "√":
        # 开方：计算当前数值的平方根（仅非负数）
        try:
            num = float(current_text)
            if num < 0:
                messagebox.showerror("错误", "不能对负数开方！")
                return
            result = math.sqrt(num)
            result_var.set(f"{result:.2f}" if isinstance(result, float) else str(result))
        except:
            messagebox.showerror("错误", "请先输入有效数字！")
    elif text == "%":
        # 百分比：当前数值÷100
        try:
            num = float(current_text)
            result = num / 100
            result_var.set(f"{result:.4f}" if isinstance(result, float) else str(result))
        except:
            messagebox.showerror("错误", "请先输入有效数字！")
    elif text == "=":
        # 等于：计算表达式
        try:
            # 兼容常见运算符号
            expr = current_text.replace("×", "*").replace("÷", "/")
            result = eval(expr)
            # 结果保留两位小数（更美观）
            result_var.set(f"{result:.2f}" if isinstance(result, float) else str(result))
        except ZeroDivisionError:
            messagebox.showerror("错误", "除数不能为0！")
            result_var.set("")
        except:
            messagebox.showerror("错误", "输入格式有误！")
            result_var.set("")
    else:
        # 数字/基础运算符：显示更友好的符号
        display_text = text.replace("*", "×").replace("/", "÷")
        result_var.set(current_text + display_text)

# 按钮样式配置（统一基础样式）
base_btn_config = {
    "font": ("微软雅黑", 18, "bold"),  # 加粗字体
    "width": 3,
    "height": 1,
    "relief": "flat",
    "bd": 0,
    "activebackground": "#222222"  # 点击时的背景色
}

# 按钮布局（新增平方/开方/百分比/退格）
buttons = [
    "C", "←", "%", "/",  # 第一行：清空、退格、百分比、除
    "7", "8", "9", "*",  # 第二行：数字、乘
    "4", "5", "6", "-",  # 第三行：数字、减
    "1", "2", "3", "+",  # 第四行：数字、加
    "0", ".", "x²", "√", # 第五行：数字、小数点、平方、开方
    "="                  # 第六行：等于（跨4列）
]

# 创建按钮框架（黑背景）
btn_frame = tk.Frame(root, bg="#0a0a0a")
btn_frame.pack(padx=25, fill="both", expand=True)

# 生成按钮（不同按钮不同配色）
row = 0
col = 0
color_map = {
    # 功能键配色
    "C": "#ff3333",          # 清空键：红色
    "←": "#ff9900",          # 退格键：橙色
    "%": "#39ff14",          # 百分比：荧光绿
    "x²": "#39ff14", "√": "#39ff14",  # 平方/开方：荧光绿
    "=": "#39ff14",          # 等于键：荧光绿
    "/": "#39ff14", "*": "#39ff14", "-": "#39ff14", "+": "#39ff14",  # 运算符：荧光绿
    ".": "#ffffff"           # 小数点：白色
}
# 数字键默认配色：浅灰底+荧光绿字
default_num_bg = "#1f1f1f"
default_num_fg = "#39ff14"

for idx, btn_text in enumerate(buttons):
    # 处理等于键（跨4列）
    if btn_text == "=":
        col = 0
        row += 1
        btn_width = 15  # 跨4列的宽度
    else:
        btn_width = 3   # 普通按钮宽度
    
    # 区分按钮配色
    if btn_text in color_map:
        if btn_text == "=":
            # 等于键特殊处理（荧光绿底+黑字）
            btn_bg = "#39ff14"
            btn_fg = "#000000"
        elif btn_text == "C":
            # 清空键（红底+白字）
            btn_bg = "#ff3333"
            btn_fg = "#ffffff"
        elif btn_text == "←":
            # 退格键（橙底+白字）
            btn_bg = "#ff9900"
            btn_fg = "#ffffff"
        else:
            # 其他功能键/运算符（黑底+荧光绿/白字）
            btn_bg = "#0a0a0a"
            btn_fg = color_map[btn_text]
    else:
        # 数字键（浅灰底+荧光绿字）
        btn_bg = default_num_bg
        btn_fg = default_num_fg

    # 创建按钮
    btn = tk.Button(
        btn_frame,
        text=btn_text,
        bg=btn_bg,
        fg=btn_fg,
        width=btn_width,
        command=lambda txt=btn_text: click_btn(txt),
        **{k:v for k,v in base_btn_config.items() if k != "width"}  # 排除width，单独设置
    )
    btn.grid(row=row, column=col, padx=8, pady=8)
    
    # 调整行列（等于键单独处理）
    if btn_text != "=":
        col += 1
        if col > 3:
            col = 0
            row += 1

# 运行窗口
root.mainloop()