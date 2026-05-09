# 1. 输入
bill = float(input("请输入餐费金额: "))
tip_rate = float(input("请输入小费比例(如15代表15%): "))

# 2. 计算
tip_amount = bill * (tip_rate / 100)  # 先算出小费是多少
total = bill + tip_amount             # 再算出总额

# 3. 格式化输出
print(f"餐费: {bill:.2f} | 小费: {tip_amount:.2f} | 总额: {total:.2f}")