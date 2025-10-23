import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageDraw, ImageFont, ImageOps


PASSWORD = "我和袁秋财源滚滚"  # 👉 设置密码


def verify_password(root):
    """密码验证"""
    pwd = simpledialog.askstring("密码验证", "请输入密码：", show="*")
    if pwd != PASSWORD:
        messagebox.showerror("错误", "密码错误，程序退出！")
        root.destroy()  # 关闭窗口
        return False
    return True


def add_filename_to_image(image_path, output_path=None, font_size=30, margin=10):
    """在图片左下角添加文件名（不含后缀）"""

    # 打开图片并矫正方向（防止保存后旋转90°的问题）
    img = Image.open(image_path)
    img = ImageOps.exif_transpose(img)

    draw = ImageDraw.Draw(img)

    # 文件名（不含扩展名）
    filename = os.path.splitext(os.path.basename(image_path))[0]

    # 使用微软雅黑字体
    font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 72)

    # 获取文字大小
    bbox = draw.textbbox((0, 0), filename, font=font)
    text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]

    # 文字位置（左下角）
    x = 30                        # 距离左边的距离
    y = img.height - text_h - 60  # 距离底部的距离

    # 绘制文字（黑字）
    draw.text((x, y), filename, font=font, fill="black")

    # 保存（保持质量，防止图片变小）
    save_path = output_path if output_path else image_path
    ext = os.path.splitext(save_path)[1].lower()

    if ext in [".jpg", ".jpeg"]:
        exif = img.info.get("exif")  # 尝试保留原图的EXIF信息
        if exif:
            img.save(save_path, quality=95, subsampling=0, exif=exif)
        else:
            img.save(save_path, quality=95, subsampling=0)
    else:
        img.save(save_path)


def process_single_file():
    """处理单张图片"""
    file_path = filedialog.askopenfilename(filetypes=[("JPG Images", "*.jpg;*.jpeg")])
    if not file_path:
        return
    try:
        add_filename_to_image(file_path)
        messagebox.showinfo("完成", f"已处理: {os.path.basename(file_path)}")
    except Exception as e:
        messagebox.showerror("错误", str(e))


def process_folder():
    """批量处理文件夹"""
    folder_path = filedialog.askdirectory()
    if not folder_path:
        return
    try:
        output_dir = os.path.join(folder_path, "output")
        os.makedirs(output_dir, exist_ok=True)

        count = 0
        for file in os.listdir(folder_path):
            if file.lower().endswith((".jpg", ".jpeg")):
                in_path = os.path.join(folder_path, file)
                out_path = os.path.join(output_dir, file)
                add_filename_to_image(in_path, out_path)
                count += 1

        messagebox.showinfo("完成", f"已处理 {count} 张图片，输出目录：\n{output_dir}")
    except Exception as e:
        messagebox.showerror("错误", str(e))


def main():
    root = tk.Tk()
    root.withdraw()  # 先隐藏主窗口

    # 验证密码
    if not verify_password(root):
        return

    root.deiconify()  # 密码正确后再显示窗口
    root.title("教务处图片P字工具")
    root.geometry("320x180")

    tk.Label(root, text="选择处理方式：", font=("微软雅黑", 12)).pack(pady=10)

    tk.Button(root, text="处理单张图片", command=process_single_file, width=20).pack(pady=5)
    tk.Button(root, text="批量处理文件夹", command=process_folder, width=20).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    main()
