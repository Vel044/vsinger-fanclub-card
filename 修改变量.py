import csv
import xml.etree.ElementTree as ET

# 文件路径
xml_file = "变量.xml"
csv_file = "数据.csv"

# 读取CSV
data_map = {}
with open(csv_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        data_map[row["编号"]] = row

# 解析XML
tree = ET.parse(xml_file)
root = tree.getroot()

# 查找所有 sampleDataSet
for dataset in root.iter():
    if "sampleDataSet" in dataset.tag:
        name = dataset.attrib.get("dataSetName")

        if name == "数据组 1":

            编号 = dataset.find(".//编号/p").text

            if 编号 in data_map:
                dataset.find(".//昵称/p").text = data_map[编号]["昵称"]
                dataset.find(".//编号/p").text = data_map[编号]["编号"]
                dataset.find(".//会籍/p").text = data_map[编号]["会籍"]

# 保存XML
tree.write("变量_修改后.xml", encoding="utf-8", xml_declaration=True)

print("修改完成")