# OpenCV 计算机视觉学习项目 / OpenCV Computer Vision Learning Project

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)

一套系统完整的 OpenCV 计算机视觉学习代码库，涵盖从图像基础操作到实际项目实战的全链路知识体系，包含 Python 实现与 FPGA 硬件加速参考设计。

A comprehensive and systematic OpenCV computer vision learning repository, covering the full pipeline from fundamental image operations to real-world project implementation, including Python implementations and FPGA hardware acceleration reference designs.

---

## 📖 目录 / Table of Contents

- [项目概述 / Project Overview](#-项目概述--project-overview)
- [目录结构 / Directory Structure](#-目录结构--directory-structure)
- [环境要求 / Environment Requirements](#-环境要求--environment-requirements)
- [学习路线 / Learning Roadmap](#-学习路线--learning-roadmap)
- [章节详解 / Chapter Details](#-章节详解--chapter-details)
  - [1. 图像的基本操作 / Basic Image Operations](#1-图像的基本操作--basic-image-operations)
  - [2. 图像的算术操作 / Image Arithmetic Operations](#2-图像的算术操作--image-arithmetic-operations)
  - [3. 图像几何变换 / Image Geometric Transformations](#3-图像几何变换--image-geometric-transformations)
  - [4. 形态学操作 / Morphological Operations](#4-形态学操作--morphological-operations)
  - [5. 图像阈值与滤波 / Image Thresholding & Filtering](#5-图像阈值与滤波--image-thresholding--filtering)
  - [6. 图像梯度 / Image Gradients](#6-图像梯度--image-gradients)
  - [7. 边缘检测与轮廓分析 / Edge Detection & Contour Analysis](#7-边缘检测与轮廓分析--edge-detection--contour-analysis)
  - [8. 直方图分析 / Histogram Analysis](#8-直方图分析--histogram-analysis)
  - [9. 傅里叶变换 / Fourier Transform](#9-傅里叶变换--fourier-transform)
- [项目实战 / Practical Projects](#-项目实战--practical-projects)
- [附加工具 / Utility Scripts](#-附加工具--utility-scripts)
- [硬件参考设计 / Hardware Reference Design](#-硬件参考设计--hardware-reference-design)
- [数据集与素材 / Datasets & Assets](#-数据集与素材--datasets--assets)
- [快速开始 / Quick Start](#-快速开始--quick-start)
- [致谢 / Acknowledgements](#-致谢--acknowledgements)

---

## 📌 项目概述 / Project Overview

本项目是一个**自底向上**构建的 OpenCV 计算机视觉学习仓库，遵循"基础理论 → 算法原理 → 代码实现 → 项目实战"的学习路径。每个模块均配有 Jupyter Notebook 交互式教程，支持逐行代码执行与即时可视化反馈。

**核心特色：**
- 🎯 **渐进式学习路径**：从像素级操作到复杂视觉任务，层层递进
- 📓 **Jupyter Notebook 驱动**：交互式教学，理论与实践紧密结合
- 🧪 **真实项目实战**：包含信用卡数字识别等工业级应用案例
- 🔧 **FPGA 硬件加速参考**：提供 Verilog HDL 实现的图像处理流水线
- 🖼️ **丰富的图像素材**：内置多样化的测试图像数据集

---

## 📂 目录结构 / Directory Structure

```
opencv-learning/
│
├── 01-基础.ipynb                        # 基础概念总览 / Fundamentals Overview
│
├── 1，图像的基本操作/                    # Basic Image Operations
│   ├── 01图像的IO操作.py                 #   图像读取、显示与保存 (cv2.imread/imshow/imwrite)
│   ├── 02-绘制几何图像.py                #   几何图形绘制 (直线、矩形、圆形、文字)
│   ├── 03-获取并修改图像中的像素点.py     #   像素级访问与修改
│   ├── 04-获取图像的属性.ipynb           #   图像属性获取 (shape, size, dtype)
│   ├── 05-图像通道的拆分与合并.ipynb     #   通道分离 (cv2.split) 与合并 (cv2.merge)
│   └── cat.png                          #   测试素材
│
├── 2，算术操作/                          # Arithmetic Operations
│   ├── 01-图像的加法.ipynb               #   cv2.add() 与 NumPy 加法的差异
│   ├── 01-图像的混合.ipynb               #   图像加权混合 (cv2.addWeighted)
│   ├── test.py                          #   补充练习
│   ├── img.png                          #   测试素材
│   └── img_1.png                        #   测试素材
│
├── 3，图像处理/                          # Image Processing
│   ├── 01-几何变换.py                    #   缩放、翻转、裁剪
│   ├── 02-图像平移.ipynb                 #   平移变换 (cv2.warpAffine)
│   ├── 03-图像旋转.ipynb                 #   旋转变换 (cv2.getRotationMatrix2D)
│   ├── 04-仿射变换.ipynb                 #   仿射变换 (cv2.getAffineTransform)
│   ├── 05-投射变换.ipynb                 #   透视/投影变换 (cv2.getPerspectiveTransform)
│   ├── 06-图像金字塔.ipynb               #   高斯金字塔与拉普拉斯金字塔
│   └── img.png                          #   测试素材
│
├── 4，形态学操作/                        # Morphological Operations
│   ├── 01-膨胀操作.ipynb                 #   膨胀 (cv2.dilate)、腐蚀 (cv2.erode)
│   └── png.png                          #   测试素材
│
├── 5，图像阈值/                          # Image Thresholding
│   ├── 01-图像阈值.ipynb                 #   全局/自适应/大津二值化
│   ├── 02-图像平滑.ipynb                 #   均值滤波、高斯滤波、中值滤波、双边滤波
│   ├── 03-开运算与闭运算.ipynb           #   开运算 (MORPH_OPEN) 与闭运算 (MORPH_CLOSE)
│   ├── 04-梯度运算.ipynb                 #   形态学梯度 (MORPH_GRADIENT)
│   ├── 05-礼帽和黑帽.ipynb               #   顶帽 (MORPH_TOPHAT) 与黑帽 (MORPH_BLACKHAT)
│   ├── img.png                          #   测试素材
│   ├── img_1.png                        #   测试素材
│   └── png.png                          #   测试素材
│
├── 6，图像梯度/                          # Image Gradients
│   ├── sobel.ipynb                      #   Sobel 算子 (cv2.Sobel)
│   ├── scharr算子.ipynb                  #   Scharr 算子 (cv2.Scharr)
│   ├── dog.png                          #   测试素材
│   └── img.png                          #   测试素材
│
├── 7，图像/                              # Advanced Image Analysis
│   ├── 图像轮廓.ipynb                    #   轮廓查找 (cv2.findContours)、轮廓特征与绘制
│   ├── canny边缘检测.ipynb               #   Canny 边缘检测算法
│   ├── 04-图像金字塔.ipynb               #   图像金字塔深入
│   └── 模板匹配.ipynb                    #   模板匹配 (cv2.matchTemplate)
│
├── 8，直方图/                            # Histogram Analysis
│   └── 01-直方图和掩码.ipynb             #   直方图计算 (cv2.calcHist)、均衡化、掩码操作
│
├── 9，傅里叶变换.ipynb                   # Fourier Transform
│                                        #   NumPy & OpenCV 实现的离散傅里叶变换
│
├── a，项目实战/                          # Capstone Projects
│   ├── 1，信用卡数字识别.py              #   基于模板匹配的信用卡卡号 OCR
│   ├── card1.png                        #   测试素材 — 信用卡正面
│   └── card2.png                        #   测试素材 — 信用卡区域
│
├── images/                              # 通用图像数据集 / General Image Dataset
│   ├── lena.jpg                         #   Lena 经典测试图
│   ├── cat.png                          #   猫咪测试图
│   ├── dog.png                          #   狗狗测试图
│   ├── car.jpg                          #   汽车测试图
│   ├── face.png                         #   人脸测试图
│   ├── figure.jpg                       #   人物测试图
│   └── square.png                       #   几何图形测试图
│
├── test.py                              # RGB565 格式转换工具
├── test2.py                             # 实时圆形物体检测与定位
├── temp.txt                             # Verilog HDL 图像处理流水线参考
├── cat2.png                             # 猫咪测试图 II
├── cat_gray.jpg                         # 猫咪灰度测试图
└── .gitignore                           # Git 忽略规则
```

---

## 🔧 环境要求 / Environment Requirements

| 依赖 / Dependency | 版本 / Version | 用途 / Purpose |
|:---|:---|:---|
| Python | ≥ 3.6 | 核心运行环境 |
| OpenCV (opencv-python) | 4.x | 计算机视觉核心库 |
| NumPy | ≥ 1.18 | 数值计算与矩阵操作 |
| Matplotlib | ≥ 3.0 | 图像可视化与绘图 |
| Pillow (PIL) | ≥ 7.0 | 辅助图像处理 |
| imutils | ≥ 0.5 | 图像处理便利函数库 |
| Jupyter Notebook / Lab | ≥ 6.0 | 交互式教程运行环境 |

### 一键安装 / One-Command Installation

```bash
pip install opencv-python numpy matplotlib pillow imutils jupyter
```

或使用精确版本复现环境：

```bash
pip install opencv-python==4.5.5.64 numpy==1.21.5 matplotlib==3.5.1 pillow==9.0.1 imutils==0.5.4 jupyter==1.0.0
```

---

## 🗺️ 学习路线 / Learning Roadmap

本仓库按照以下知识图谱组织，建议按序学习：

```
┌──────────────────────────────────────────────────────────────┐
│                      学习路径 / Learning Path                  │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ① 图像基本操作 ──► ② 算术运算 ──► ③ 几何变换                │
│       │                  │               │                   │
│       ▼                  ▼               ▼                   │
│  像素读写/通道/属性   加法/混合        平移/旋转/仿射/透视     │
│                                                              │
│                          ▼                                   │
│  ④ 形态学 ◄── ⑤ 阈值与滤波 ◄── ⑥ 图像梯度                   │
│       │            │                │                        │
│       ▼            ▼                ▼                        │
│  膨胀/腐蚀     二值化/平滑        Sobel/Scharr                │
│  开闭运算     高斯/中值/双边      边缘特征提取                │
│                                                              │
│                          ▼                                   │
│              ⑦ 边缘检测与轮廓分析                             │
│                     │                                        │
│                     ▼                                        │
│              Canny / 轮廓查找 / 模板匹配                       │
│                                                              │
│                          ▼                                   │
│              ⑧ 直方图分析 ──► ⑨ 傅里叶变换                    │
│                     │               │                        │
│                     ▼               ▼                        │
│             均衡化/掩码        频域滤波基础                     │
│                                                              │
│                          ▼                                   │
│                  🏆 项目实战                                  │
│              信用卡数字识别                                   │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

| 阶段 / Phase | 模块 / Module | 难度 / Level | 建议学时 / Hours |
|:---:|:---|:---:|:---:|
| I | 图像基本操作 + 算术运算 | 🟢 入门 | 2-3 |
| II | 几何变换 + 形态学 | 🟡 基础 | 3-4 |
| III | 阈值分割 + 滤波 + 梯度 | 🟡 基础 | 4-6 |
| IV | 边缘检测 + 轮廓 + 模板匹配 | 🟠 进阶 | 4-6 |
| V | 直方图 + 傅里叶变换 | 🟠 进阶 | 3-4 |
| VI | 项目实战 | 🔴 综合 | 4-8 |

---

## 📘 章节详解 / Chapter Details

### 1. 图像的基本操作 / Basic Image Operations

**核心知识点 / Key Concepts：**
- `cv2.imread()` / `cv2.imshow()` / `cv2.imwrite()` — 图像的读取、显示与保存全流程
- `cv2.line()` / `cv2.rectangle()` / `cv2.circle()` / `cv2.putText()` — 几何图形与文字渲染
- NumPy 数组索引访问像素值（`img[y, x]`），理解 BGR 色彩空间
- `img.shape` / `img.size` / `img.dtype` — 图像元数据属性
- `cv2.split()` / `cv2.merge()` — 通道拆分与合并，理解 B/G/R 三通道结构

**涉及的 OpenCV API：**
`imread`, `imshow`, `imwrite`, `line`, `rectangle`, `circle`, `ellipse`, `putText`, `split`, `merge`

---

### 2. 图像的算术操作 / Image Arithmetic Operations

**核心知识点 / Key Concepts：**
- OpenCV `cv2.add()` 与 NumPy `+` 运算符的核心差异：饱和运算 vs 模运算
- `cv2.addWeighted()` — 图像混合（Blending），理解 α 与 β 权重的视觉效果
- 图像融合的数学原理：$g(x) = \alpha \cdot f_1(x) + \beta \cdot f_2(x) + \gamma$

**涉及的 OpenCV API：**
`add`, `addWeighted`, `subtract`

---

### 3. 图像几何变换 / Image Geometric Transformations

**核心知识点 / Key Concepts：**
- `cv2.warpAffine()` — 2×3 仿射变换矩阵驱动的图像平移与旋转
- `cv2.getRotationMatrix2D()` — 围绕任意中心点的旋转矩阵构建
- `cv2.getAffineTransform()` — 三点映射仿射变换（保持平行性）
- `cv2.getPerspectiveTransform()` — 四点映射透视变换（保持直线性）
- `cv2.pyrDown()` / `cv2.pyrUp()` — 高斯金字塔与拉普拉斯金字塔的多尺度分解

**涉及的 OpenCV API：**
`warpAffine`, `getRotationMatrix2D`, `getAffineTransform`, `warpPerspective`, `getPerspectiveTransform`, `pyrDown`, `pyrUp`

---

### 4. 形态学操作 / Morphological Operations

**核心知识点 / Key Concepts：**
- `cv2.dilate()` — 膨胀：局部最大值滤波，扩大亮区域
- `cv2.erode()` — 腐蚀：局部最小值滤波，收缩亮区域
- `cv2.getStructuringElement()` — 结构元素设计（矩形 `MORPH_RECT`、椭圆 `MORPH_ELLIPSE`、十字形 `MORPH_CROSS`）
- 形态学操作的集合论基础与二值图像处理应用

**涉及的 OpenCV API：**
`dilate`, `erode`, `getStructuringElement`

---

### 5. 图像阈值与滤波 / Image Thresholding & Filtering

**核心知识点 / Key Concepts：**

**阈值分割：**
- `cv2.threshold()` — 五种阈值模式：`BINARY`、`BINARY_INV`、`TRUNC`、`TOZERO`、`TOZERO_INV`
- `cv2.adaptiveThreshold()` — 自适应阈值（均值 `ADAPTIVE_THRESH_MEAN_C`、高斯 `ADAPTIVE_THRESH_GAUSSIAN_C`）
- Otsu 大津法自动阈值选择原理

**图像平滑：**
- 均值滤波 (`cv2.blur`) — 简单平均卷积核
- 高斯滤波 (`cv2.GaussianBlur`) — 加权正态分布核，保留边缘优于均值
- 中值滤波 (`cv2.medianBlur`) — 非线性滤波，椒盐噪声的克星
- 双边滤波 (`cv2.bilateralFilter`) — 保边去噪，同时考虑空间距离与像素强度差异

**形态学高级操作：**
- 开运算 (`cv2.MORPH_OPEN`)：先腐蚀后膨胀，去除小噪点
- 闭运算 (`cv2.MORPH_CLOSE`)：先膨胀后腐蚀，填充小孔洞
- 形态学梯度 (`cv2.MORPH_GRADIENT`)：膨胀 - 腐蚀 = 边缘提取
- 顶帽变换 (`cv2.MORPH_TOPHAT`)：原图 - 开运算 = 亮特征提取
- 黑帽变换 (`cv2.MORPH_BLACKHAT`)：闭运算 - 原图 = 暗特征提取

**涉及的 OpenCV API：**
`threshold`, `adaptiveThreshold`, `blur`, `GaussianBlur`, `medianBlur`, `bilateralFilter`, `morphologyEx`

---

### 6. 图像梯度 / Image Gradients

**核心知识点 / Key Concepts：**
- Sobel 算子 — 一阶导数边缘检测：
  - 水平梯度核 $\begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix}$，垂直梯度核 $\begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}$
- Scharr 算子 — 增强型 Sobel，对弱边缘更敏感：
  - 水平核 $\begin{bmatrix} -3 & 0 & 3 \\ -10 & 0 & 10 \\ -3 & 0 & 3 \end{bmatrix}$
- `cv2.Sobel()` 的 `dx`、`dy`、`ksize` 参数意义与梯度方向计算
- 梯度幅值计算：$|G| = \sqrt{G_x^2 + G_y^2}$ 或近似 $|G| = |G_x| + |G_y|$

**涉及的 OpenCV API：**
`Sobel`, `Scharr`, `convertScaleAbs`, `addWeighted`

---

### 7. 边缘检测与轮廓分析 / Edge Detection & Contour Analysis

**核心知识点 / Key Concepts：**

**Canny 边缘检测：**
- 多阶段算法：高斯平滑 → 梯度计算 → 非极大值抑制 → 双阈值滞后阈值化
- `threshold1`（低阈值）与 `threshold2`（高阈值）的调参策略：推荐比例 1:2 或 1:3

**轮廓分析：**
- `cv2.findContours()` — `RETR_EXTERNAL` / `RETR_LIST` / `RETR_TREE` 轮廓检索模式
- `cv2.drawContours()` — 轮廓绘制与可视化
- 轮廓特征计算：面积 (`cv2.contourArea`)、周长 (`cv2.arcLength`)、边界矩形 (`cv2.boundingRect`)、最小外接圆 (`cv2.minEnclosingCircle`)

**模板匹配：**
- `cv2.matchTemplate()` — 六种匹配方法：`TM_SQDIFF`、`TM_CCORR`、`TM_CCOEFF` 及其归一化变体
- 归一化相关系数匹配 ($TM\_CCOEFF\_NORMED$) 的统计学含义

**涉及的 OpenCV API：**
`Canny`, `findContours`, `drawContours`, `contourArea`, `arcLength`, `boundingRect`, `minEnclosingCircle`, `matchTemplate`, `minMaxLoc`

---

### 8. 直方图分析 / Histogram Analysis

**核心知识点 / Key Concepts：**
- `cv2.calcHist()` — 亮度直方图与彩色直方图计算
- `cv2.equalizeHist()` — 直方图均衡化：增强图像全局对比度
- `cv2.createCLAHE()` — 自适应直方图均衡化 (CLAHE)：局部对比度增强，避免噪声放大
- 掩码 (`mask`) 在直方图统计中的应用：选择性区域分析
- `plt.hist()` / `plt.plot()` — Matplotlib 可视化直方图分布

**涉及的 OpenCV API：**
`calcHist`, `equalizeHist`, `createCLAHE`

---

### 9. 傅里叶变换 / Fourier Transform

**核心知识点 / Key Concepts：**
- `np.fft.fft2()` — 二维离散傅里叶变换 (DFT)，将空域图像转换到频域
- `np.fft.fftshift()` — 频谱中心化，将低频分量移至图像中心
- 幅度谱 (Magnitude Spectrum) 与相位谱 (Phase Spectrum) 的物理意义
- `np.fft.ifft2()` — 逆傅里叶变换，频域回到空域
- 频域滤波的基本概念：低通滤波（去噪/平滑）、高通滤波（边缘增强）

**涉及的 API：**
`np.fft.fft2`, `np.fft.fftshift`, `np.fft.ifft2`, `np.fft.ifftshift`, `cv2.magnitude`

---

## 🏆 项目实战 / Practical Projects

### 信用卡数字识别 / Credit Card Digit Recognition

**文件：** `a，项目实战/1，信用卡数字识别.py`

**技术栈 / Tech Stack：**
- 模板匹配 (Template Matching)
- 轮廓检测与排序 (Contour Detection & Sorting)
- 图像预处理流水线 (Preprocessing Pipeline)
- 形态学操作 (Morphological Operations)

**算法流程 / Algorithm Pipeline：**
```
输入图像
  │
  ├─► 灰度化 + 顶帽变换（增强亮数字区域）
  │
  ├─► Sobel 梯度计算 + 闭运算（连接数字笔画断点）
  │
  ├─► Otsu 二值化 + 闭运算
  │
  ├─► 轮廓检测 → imutils.contours.sort_contours() 从左到右排序
  │
  ├─► 每个数字区域与模板 (0-9) 逐一匹配
  │
  └─► 输出识别结果
```

**涉及技术 / Techniques Used：**
灰度化、顶帽变换、Sobel梯度、Otsu二值化、形态学闭运算、轮廓检测、轮廓排序、模板匹配、ROI提取

---

## 🔧 附加工具 / Utility Scripts

### `test.py` — RGB565 格式转换器

**功能：** 嵌入式/FPGA 图像系统常用的 RGB565 格式 ↔ 标准 RGB888 格式双向转换工具。

**核心函数：**

| 函数 / Function | 功能 / Purpose |
|:---|:---|
| `rgb565_to_rgb888(rgb565_value)` | 单个 16-bit RGB565 → 8-bit RGB (R, G, B) 三元组 |
| `rgb565_data_to_image(rgb565_data, width, height, output_path)` | 二进制 RGB565 字节流 → 标准图片文件 |
| `rgb565_file_to_image(input_file, width, height, output_path)` | RGB565 二进制文件 → 标准图片文件（便捷封装） |

**技术细节：**
- RGB565 位布局：`[R:5bit][G:6bit][B:5bit]` = 16-bit per pixel
- 5-bit R → 8-bit R：$R_8 = R_5 \times 255 \div 31$
- 6-bit G → 8-bit G：$G_8 = G_6 \times 255 \div 63$
- 支持 Little-Endian / Big-Endian 字节序切换 (`struct.unpack('<H'` / `'>H'`)

---

### `test2.py` — 实时圆形物体检测与定位

**功能：** 基于摄像头实时视频流的圆形物体检测、质心定位与圆度评估系统。

**处理流水线 / Processing Pipeline：**

```
摄像头采集 (cv2.VideoCapture)
    │
    ├─► 灰度化 (cv2.cvtColor → COLOR_BGR2GRAY)
    │
    ├─► 高斯滤波 (cv2.GaussianBlur, kernel=9×9)
    │
    ├─► 二值化 (cv2.threshold → THRESH_BINARY, threshold=127)
    │
    ├─► 开运算 (cv2.MORPH_OPEN, kernel=ELLIPSE 7×7)
    │   └─ 去除小噪声点
    │
    ├─► 闭运算 (cv2.MORPH_CLOSE, kernel=ELLIPSE 7×7)
    │   └─ 填充内部孔洞
    │
    ├─► 轮廓检测 (cv2.findContours → RETR_EXTERNAL)
    │
    ├─► 圆度评估 (Circularity = 4π·Area / Perimeter²)
    │   └─ 筛选最接近正圆的物体
    │
    ├─► 边界框绘制 + 中心坐标标注
    │
    └─► 实时显示 (cv2.imshow, resize → 1280×720)
```

**关键指标：**
- **圆度公式：** $Circularity = \frac{4\pi \cdot A}{P^2}$，完美圆形 = 1.0
- **显示信息：** 矩形边界框 (绿色)、中心坐标 (红色)、圆度值 (蓝色)
- **屏幕分辨率：** 1280×720
- **退出方式：** 按 `Q` 键

**涉及的 OpenCV 技术：**
视频捕获、色彩空间转换、高斯滤波、二值化、开/闭运算、轮廓检测与分析、圆度计算、实时可视化

---

## 🔌 硬件参考设计 / Hardware Reference Design

### `temp.txt` — CMOS 图像处理流水线 (Verilog HDL)

**模块名：** `cmos_8_16bit`

**功能概述：** 完整的 FPGA 图像处理流水线，接收 8-bit CMOS 传感器原始数据，逐级处理后输出 16-bit RGB565 图像数据。

**处理流水线 / Processing Pipeline：**

```
CMOS Sensor (8-bit Raw)
    │
    ├─► 8→16 bit 数据拼接 ──► RGB565 原始输出
    │
    ├─► 灰度化 (Grayscale)
    │   └─ Y = (77R + 150G + 29B) >> 8
    │
    ├─► 高斯滤波 (Gaussian Filter, 3×3)
    │   └─ Kernel: [1 2 1; 2 4 2; 1 2 1] / 16
    │
    ├─► 二值化 (Binarization, Threshold=128)
    │
    ├─► Sobel 边缘检测 (Sobel Edge Detection)
    │   ├─ Gx = [-1 0 1; -2 0 2; -1 0 1]
    │   ├─ Gy = [-1 -2 -1; 0 0 0; 1 2 1]
    │   └─ Magnitude = |Gx| + |Gy|
    │
    └─► 输出选择 (MUX)
        └─ 优先级: Sobel > 二值化 > 高斯 > 灰度 > 原始RGB
```

**模块特性 / Features：**
- 独立使能控制：`gray_en`、`gauss_en`、`binary_en`、`sobel_en` 可逐级开关
- 3×3 行缓冲滑动窗口架构，共享于高斯滤波与 Sobel 计算
- 流水线化设计，延迟补偿的数据有效信号同步
- 时钟分频：PCLK → Pixel_CLK (2 分频)
- 自动场同步复位

**技术参数 / Technical Specifications：**

| 参数 / Parameter | 值 / Value |
|:---|:---|
| 输入位宽 / Input Width | 8-bit raw CMOS data |
| 输出格式 / Output Format | 16-bit RGB565 |
| 灰度公式 / Gray Formula | ITU-R BT.601 (0.299R + 0.587G + 0.114B) |
| 高斯核 / Gaussian Kernel | 3×3, σ ≈ 0.85, sum=16 |
| 二值化阈值 / Binary Threshold | 128 |
| Sobel 核 / Sobel Kernel | Standard 3×3 |
| FPGA 厂商 / Vendor | Gowin (高云) / GTP 原语 |

> **注意：** 该文件为 Verilog HDL 参考设计，需在对应 FPGA 开发环境中综合与布局布线，非 Python 可执行代码。该模块与 `test.py`（RGB565 转换工具）和 `test2.py`（实时检测）形成“软件算法验证 → 硬件加速实现”的完整闭环。

---

## 🖼️ 数据集与素材 / Datasets & Assets

| 路径 / Path | 类型 / Type | 描述 / Description |
|:---|:---|:---|
| `images/lena.jpg` | 经典测试图 | 图像处理领域最著名的标准测试图像 |
| `images/cat.png` | 动物 | 用于通道操作、滤波效果对比 |
| `images/dog.png` | 动物 | 梯度计算与边缘检测测试 |
| `images/car.jpg` | 场景 | 几何变换效果演示 |
| `images/face.png` | 人脸 | 轮廓检测与特征分析 |
| `images/figure.jpg` | 人物 | 阈值分割与形态学测试 |
| `images/square.png` | 几何 | 基本图形绘制参考 |
| `cat2.png` | 动物 | 傅里叶变换频域分析素材 |
| `cat_gray.jpg` | 灰度图 | 直方图分析最佳素材 |
| `a，项目实战/card1.png` | 文档 | 信用卡正面，OCR 项目输入 |
| `a，项目实战/card2.png` | 文档 | 信用卡数字区域特写 |

---

## 🚀 快速开始 / Quick Start

### 1. 克隆仓库 / Clone Repository

```bash
git clone https://github.com/Frantskip/opencv-learning.git
cd opencv-learning
```

### 2. 安装依赖 / Install Dependencies

```bash
pip install -r requirements.txt
```

若未提供 `requirements.txt`，请执行：

```bash
pip install opencv-python numpy matplotlib pillow imutils jupyter
```

### 3. 启动 Jupyter / Launch Jupyter

```bash
jupyter notebook
```

### 4. 按序学习 / Start Learning

推荐从 `01-基础.ipynb` 开始，然后按 `1 → 2 → ... → 9 → a` 的顺序逐章学习。

### 5. 运行独立脚本 / Run Standalone Scripts

```bash
# RGB565 格式转换测试
python test.py

# 实时圆形检测（需要摄像头）
python test2.py

# 信用卡数字识别
cd "a，项目实战"
python "1，信用卡数字识别.py"
```

---

## 📚 参考文献 / References

1. Bradski, G., & Kaehler, A. (2008). *Learning OpenCV: Computer Vision with the OpenCV Library*. O'Reilly Media.
2. Gonzalez, R. C., & Woods, R. E. (2018). *Digital Image Processing* (4th ed.). Pearson.
3. Szeliski, R. (2010). *Computer Vision: Algorithms and Applications*. Springer.
4. OpenCV Official Documentation: [https://docs.opencv.org/](https://docs.opencv.org/)
5. ITU-R BT.601 — Studio encoding parameters of digital television for standard 4:3 and wide-screen 16:9 aspect ratios.

---

## 🤝 致谢 / Acknowledgements

- 感谢 OpenCV 开源社区的无私贡献
- 感谢各章节教程中使用的标准测试图像资源的提供者
- 本仓库中的 FPGA 参考设计基于 Gowin (高云) 半导体 GTP 原语

---

## 📄 许可 / License

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

This project is licensed under the MIT License.

---

<p align="center">
  <b>⭐ 如果这个项目对你有帮助，请给一个 Star！</b><br>
  <b>⭐ If this project helps you, please give it a Star!</b>
</p>
