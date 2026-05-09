# 1. 获取输入（把文字转成小数）
celsius = float(input("请输入摄氏度: "))

# 2. 直接计算结果
fahrenheit = (celsius * 9/5) + 32

# 3. 打印结果
print(f"{celsius:.2f} 摄氏度 = {fahrenheit:.2f} 华氏度")
