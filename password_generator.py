import random

# 1. 想要多长？
length = int(input("请输入密码长度: "))

# 2. 把你能想到的字符全打出来，这就是你的“零件库”
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

# 3. 电脑随机抓，抓够次数
# 我们先准备一个空盒子
password = ""

# 循环抓取：你想要多长，我就抓几次
for i in range(length):
    password = password + random.choice(chars)

# 4. 看看抓出来的是啥
print(f"生成的密码是: {password}")