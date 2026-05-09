# 1. 获取输入（记得转成小数 float）
weight = float(input("请输入体重 (kg): "))
height = float(input("请输入身高 (m): "))

# 2. 计算 BMI 数值
# 公式：BMI = 体重 / (身高 * 身高)
bmi = weight / (height ** 2)

# 3. 根据数值进行逻辑判断
if bmi < 18.5:
    status = "偏瘦"
elif bmi < 24:
    status = "正常"
elif bmi < 28:
    status = "偏胖"
else:
    status = "肥胖"

# 4. 输出结果
print("-" * 20)
print(f"您的 BMI 数值是: {bmi:.2f}")
print(f"身体状态评估: {status}")
print("-" * 20)