import csv
from pathlib import Path
# 确保 data 目录存在
data_dir = Path("data") # Path=路径
data_dir.mkdir(exist_ok=True) # mkdir=创建目录；exist_ok=存在也不报错
rows = [
    # student_id, name, class_name, physics, math, attendance
    (1,"张三","一班", 85, 90, 0.98),
    (2, "李四", "一班", 72, 65, 0.90),
    (3, "王五", "一班", 58, 61, 0.75),
    (4, "赵六", "一班", 91, 88, 1.00),
    (5, "钱七", "一班", 66, 70, 0.85),
    (6, "孙八", "二班", 78, 82, 0.92),
    (7, "周九", "二班", 45, 50, 0.60),
    (8, "吴十", "二班", 88, 92, 0.97),
    (9, "郑一", "二班", 73, 68, 0.88),
    (10, "王二", "二班", 95, 96, 1.00),
    (11, "冯三", "三班", 60, 58, 0.80),
    (12, "陈四", "三班", 82, 79, 0.93),
    (13, "褚五", "三班", 55, 62, 0.70),
    (14, "卫六", "三班", 90, 85, 0.99),
    (15, "蒋七", "三班", 68, 72, 0.86),
    (16, "沈八", "一班", 77, 81, 0.91),
    (17, "韩九", "二班", 64, 59, 0.78),
    (18, "杨十", "三班", 86, 90, 0.96),
    (19, "朱一", "一班", 52, 48, 0.65),
    (20, "秦二", "二班", 79, 83, 0.94),
]
header = ["student_id", "name", "class_name", "physics", "math", "attendance"]

with open(data_dir / "scores.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)