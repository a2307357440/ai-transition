import pandas as pd # pd 是 pandas 的常用别名
# 1. 读取 CSV
df = pd.read_csv("data/scores.csv") # read_csv=读取 CSV 文件,df = DataFrame 数据框（表格）
print("数据前5行:")
print(df.head()) # head=头部，默认前5行
# 2. 看形状、列名、信息
print("\n形状 shape(行数, 列数):", df.shape)
print("列名 columns:", df.columns.tolist())  # tolist=转成普通列表
print("数据信息 info:")
df.info() # 看每列类型和缺失情况
# 3. 看统计描述
print("\n数值列描述 describe:")
print(df.describe()) # describe=描述性统计,均值、标准差、最小、最大、四分位
# 4. 选单列 / 多列
physics_scores = df["physics"] # 取一列 -> Series（序列）
print("\n物理成绩前5个:")
print(physics_scores.head())

subset = df[["name", "physics", "math"]] # 取多列，注意双中括号
print("\n姓名+物理+数学：")
print(subset.head())
# 5. 筛选行：物理 > 80
high_physics = df[df["physics"] > 80] # 布尔索引 boolean indexing
print("\n物理成绩 > 80 的学生：")
print(high_physics[["name", "physics"]])
# 6. 筛选：物理及格且数学及格
pass_both = df[(df["physics"] >= 60) & (df["math"] >= 60)] # & 表示并且
print("\n物理及格且数学及格的学生:")
print(pass_both[["name", "physics", "math"]])
# 7. 新增一列：总分
df["total"] = df["physics"] + df["math"] # 直接相加两列，逐行算
print("\n加了 total 列后前5行:")
print(df[["name", "physics", "math", "total"]].head())
# 8. 排序：按总分从高到低
df_sorted = df.sort_values(by="total", ascending=False)  # sort_values=按值排序
print("\n按总分降序前5:")
print(df_sorted[["name", "total"]].head())
# 9. 保存清洗后的数据（不写行索引 index）
df.to_csv("data/scores_with_total.csv", index=False)
print("\n已保存 data/scores_with_total.csv")