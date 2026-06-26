import cv2

img = cv2.imread("img_1.png")  # 替换为你的图片路径

# 方法1：尝试色彩空间转换，判断是否为BGR
try:
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    print("图片为BGR格式（可成功转换为HSV）")
except cv2.error:
    print("图片可能已为非BGR格式（如HSV），或不支持转换")

# 方法2：分析像素值范围（以HSV为例）
if len(img.shape) == 3 and img.shape[2] == 3:
    h_channel = img[:, :, 0]  # HSV的H通道范围：0~180（OpenCV中）
    if h_channel.min() >= 0 and h_channel.max() <= 180:
        print("H通道值符合HSV范围，图片可能为HSV格式")
    else:
        print("H通道值不符合HSV范围，更可能是RGB/BGR类格式")

# 方法3：自定义函数分析RGB/YUV（参考像素值分布）
def check_rgb_yuv(image):
    is_rgb_like = all(0 <= channel.min() and channel.max() <= 255 for channel in cv2.split(image))
    # YUV的Y通道典型范围：16~235，U/V通道范围：16~240（8比特量化）
    y_like = 16 <= image[:, :, 0].min() and image[:, :, 0].max() <= 235
    uv_like = 16 <= image[:, :, 1].min() and image[:, :, 1].max() <= 240 and \
              16 <= image[:, :, 2].min() and image[:, :, 2].max() <= 240
    if is_rgb_like and not (y_like and uv_like):
        return "更可能是RGB/BGR色彩空间"
    elif (y_like and uv_like) and not is_rgb_like:
        return "更可能是YUV色彩空间"
    else:
        return "无法明确区分，可能需要更多信息"

print(check_rgb_yuv(img))