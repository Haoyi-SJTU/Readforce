# 以float格式读取力传感器 每秒读一次 单位N

import serial
import time
import struct

# 配置串口参数
port = '/dev/ttyUSB0'  # 根据实际情况修改串口号
baudrate = 19200
bytesize = serial.EIGHTBITS
parity = serial.PARITY_NONE
stopbits = serial.STOPBITS_ONE
timeout = 1  # 读取超时时间（秒）

port1_long = b'\x01\x03\x03\x00\x00\x02\xC4\x4F' # 读第1路测量值 long
port1_float = b'\x01\x03\x01\x00\x00\x02\xC5\xF7' # 读第1路测量值 float

def readforce():
    try:
        # 打开串口
        with serial.Serial(port=port, baudrate=baudrate, bytesize=bytesize,
                          parity=parity, stopbits=stopbits, timeout=timeout) as ser:
            # 清空缓冲区
            ser.reset_input_buffer()
            ser.reset_output_buffer()
            
            # 发送请求帧
            ser.write(port1_float)
            # print(f"发送请求: {port1_float.hex(' ').upper()}")
            time.sleep(0.05)# 等待设备响应
            response = ser.read(8)# 读取响应（固定8字节）
            
            # if not response:
            #     raise TimeoutError("未收到响应数据")
            if response:
                # debug
                # print(f"收到响应: {response.hex(' ').upper()}")

                # long型转换 正负号没有处理
                # data_bytes = response[3:7]
                # decimal_value = (int.from_bytes(data_bytes, byteorder='big', signed=False))# 大端序转换（32位无符号整数）
                # print(f"十进制: {decimal_value}")
            
                # float型转换
                float_bytes = response[3:7]  # 提取索引3到6的字节
                float_value = struct.unpack('>f', float_bytes)[0]# 大端序解析为浮点数
                float_value = float_value * 9.7954
                timenow = time.time() - 1748000000
                print(f"time %.3f \t force {float_value} N" % timenow)

    except Exception as e:
        print(f"发生错误: {str(e)}")

if __name__ == "__main__":
    try:
        while True:
            readforce()
            time.sleep(1)     # 等待1秒
    except KeyboardInterrupt:
        print("\n程序已手动终止")