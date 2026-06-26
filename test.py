from PIL import Image
import struct

def rgb565_to_rgb888(rgb565_value):
    """
    将单个16位RGB565值转换为8位RGB三元组 (R, G, B)
    :param rgb565_value: 16位的RGB565数值（整数）
    :return: (R, G, B) 每个值范围0-255
    """
    # 提取5位R、6位G、5位B
    r = (rgb565_value >> 11) & 0x1F  # 0x1F = 31，保留低5位
    g = (rgb565_value >> 5) & 0x3F   # 0x3F = 63，保留低6位
    b = rgb565_value & 0x1F          # 保留低5位
    
    # 扩展到8位（0-255）
    r_8 = r * 255 // 31
    g_8 = g * 255 // 63
    b_8 = b * 255 // 31
    
    return (r_8, g_8, b_8)

def rgb565_data_to_image(rgb565_data, width, height, output_path):
    """
    将RGB565字节数据转换为图片并保存
    :param rgb565_data: RGB565二进制数据（bytes类型）
    :param width: 图片宽度（像素）
    :param height: 图片高度（像素）
    :param output_path: 输出图片路径（如 "output.png"）
    """
    try:
        # 验证数据长度：每个像素2字节，总长度应等于 width*height*2
        expected_length = width * height * 2
        if len(rgb565_data) != expected_length:
            raise ValueError(
                f"数据长度不匹配！预期{expected_length}字节，实际{len(rgb565_data)}字节"
            )
        
        # 创建空白图片（RGB模式）
        img = Image.new("RGB", (width, height))
        pixels = img.load()  # 获取像素操作对象
        
        # 逐像素解析RGB565数据并赋值
        index = 0
        for y in range(height):
            for x in range(width):
                # 读取2字节的RGB565数据（小端/大端根据你的数据格式调整，默认小端）
                # 若数据是大端，把 '<H' 改成 '>H'
                rgb565_value = struct.unpack('<H', rgb565_data[index:index+2])[0]
                index += 2
                
                # 转换为8位RGB
                r, g, b = rgb565_to_rgb888(rgb565_value)
                pixels[x, y] = (r, g, b)
        
        # 保存图片
        img.save(output_path)
        print(f"图片已保存到：{output_path}")
        
    except Exception as e:
        print(f"转换失败：{str(e)}")

def rgb565_file_to_image(input_file, width, height, output_path):
    """
    从RGB565二进制文件读取数据并转换为图片
    :param input_file: RGB565数据文件路径
    :param width: 图片宽度
    :param height: 图片高度
    :param output_path: 输出图片路径
    """
    try:
        with open(input_file, "rb") as f:
            rgb565_data = f.read()
        rgb565_data_to_image(rgb565_data, width, height, output_path)
    except FileNotFoundError:
        print(f"错误：找不到文件 {input_file}")
    except Exception as e:
        print(f"读取文件失败：{str(e)}")

# ------------------- 示例使用 -------------------
if __name__ == "__main__":
    # 示例1：从RGB565二进制文件转换（推荐）
    # 替换为你的文件路径、图片宽高、输出路径
    # rgb565_file_to_image(
    #     input_file="rgb565_data.bin",  # 你的RGB565数据文件
    #     width=320,                     # 图片宽度（根据实际数据调整）
    #     height=240,                    # 图片高度（根据实际数据调整）
    #     output_path="output_from_file.png"
    # )
    
    # 示例2：直接使用字节数组转换（测试用）
    # 生成一个2x2的测试RGB565数据（红、绿、蓝、白）
    test_rgb565_data = struct.pack('<4H', 0xF800, 0x07E0, 0x001F, 0xFFFF)
    rgb565_data_to_image(
        rgb565_data=test_rgb565_data,
        width=2,
        height=2,
        output_path="test_2x2.png"
    )
