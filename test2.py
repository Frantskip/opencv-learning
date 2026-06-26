import cv2
from matplotlib import pyplot as plt
import numpy as np

# 创建视频捕获对象
cap = cv2.VideoCapture(0)

# 检查摄像头是否成功打开
if not cap.isOpened():
    print("无法打开摄像头")
    exit()

print("正在显示视频。按 'q' 键退出。")

# 设置显示窗口大小
DISPLAY_WIDTH = 1280
DISPLAY_HEIGHT = 720

# 循环读取和显示视频帧
while True:
    # 读取一帧图像
    ret, frame = cap.read()
    
    # 检查是否成功读取图像
    if not ret:
        print("无法获取图像帧或视频已结束")
        break
    
    # 保存原始彩色图像用于显示
    original_frame = frame.copy()
    
    # 将图像转换为灰度
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # 添加高斯滤波，参数说明：
    # 第一个参数：输入图像
    # 第二个参数：高斯核大小 (宽, 高)，必须为正数且为奇数
    # 第三个参数：X方向的标准差，控制模糊程度
    # 第四个参数：Y方向的标准差，若设为0则使用X方向的值
    blurred_frame = cv2.GaussianBlur(gray_frame, (9, 9), 0)
    
    # 添加二值化处理，参数说明：
    # 第一个参数：输入图像
    # 第二个参数：阈值（像素值大于此值设为maxval，否则设为0）
    # 第三个参数：最大值（通常为255，表示白色）
    # 第四个参数：阈值类型（THRESH_BINARY表示大于阈值为maxval，否则为0）
    # 函数返回两个值：阈值本身和二值化后的图像
    _, binary_frame = cv2.threshold(blurred_frame, 127, 255, cv2.THRESH_BINARY)
    
    # 添加开运算处理，参数说明：
    # 第一步：定义结构元素（内核）
    # cv2.getStructuringElement(形状, 大小)
    # 形状可以是cv2.MORPH_RECT(矩形), cv2.MORPH_ELLIPSE(椭圆), cv2.MORPH_CROSS(十字形)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    
    # 第二步：应用开运算
    # cv2.morphologyEx(输入图像, 操作类型, 结构元素)
    # 开运算 = 腐蚀 + 膨胀，用于去除小噪声点
    opened_frame = cv2.morphologyEx(binary_frame, cv2.MORPH_OPEN, kernel)
    
    # 应用闭运算，用于填充小孔
    closed_frame = cv2.morphologyEx(opened_frame, cv2.MORPH_CLOSE, kernel)
    
    # ========== 新增部分：检测并框选最标准的圆形物体 ==========
    # 查找轮廓 - 修复OpenCV版本兼容性问题
    # OpenCV 3.x版本返回三个值，OpenCV 4.x版本返回两个值
    try:
        # 尝试OpenCV 4.x版本的解包方式
        contours, _ = cv2.findContours(closed_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    except ValueError:
        # 如果失败，尝试OpenCV 3.x版本的解包方式
        _, contours, _ = cv2.findContours(closed_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 存储最标准圆形的信息
    best_circle = None
    best_circularity = 0
    best_contour = None
    
    # 遍历所有轮廓，寻找最标准的圆形
    for contour in contours:
        # 计算轮廓的面积
        area = cv2.contourArea(contour)
        
        # 计算轮廓的周长（弧长）
        perimeter = cv2.arcLength(contour, True)  # True表示闭合轮廓
        
        # 筛选条件：面积和周长都足够大，避免检测到小噪声
        if area > 100 and perimeter > 100:
            # 计算圆度 (4π*面积/周长²)，圆度接近1表示越接近圆形
            circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0
            
            # 寻找圆度最接近1的轮廓
            if abs(circularity - 1) < abs(best_circularity - 1):
                best_circularity = circularity
                best_contour = contour
    
    # 如果找到了最标准的圆形，绘制矩形框和中心坐标
    if best_contour is not None:
        # 计算轮廓的边界矩形
        x, y, w, h = cv2.boundingRect(best_contour)
        
        # 在原始图像上绘制矩形框
        cv2.rectangle(original_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # 计算矩形框的中心坐标
        center_x = x + w // 2
        center_y = y + h // 2
        
        # 在框上方显示矩形的中心坐标
        cv2.putText(original_frame, f'中心坐标: ({center_x}, {center_y})', 
                   (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        
        # 在中心坐标处绘制一个红点，方便查看
        cv2.circle(original_frame, (center_x, center_y), 3, (0, 0, 255), -1)
        
        # 显示圆度值
        cv2.putText(original_frame, f'圆度: {best_circularity:.2f}', 
                   (x, y - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
    
    # 调整图像大小为1280*720
    resized_frame = cv2.resize(original_frame, (DISPLAY_WIDTH, DISPLAY_HEIGHT))
    
    # 显示处理后的图像
    cv2.imshow('最标准圆形检测与中心坐标显示', resized_frame)
    
    # 按下 'q' 键退出循环
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 释放资源
cap.release()
cv2.destroyAllWindows()