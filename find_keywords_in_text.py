import os
import re
import json

def search_keyword_in_files(keyword_list, directory):
    adict = {}
    for keyword in keyword_list:
        # 遍历目录下的所有文件
        for root, _, files in os.walk(directory):
            for file_name in files:
                file_path = os.path.join(root, file_name)
                # 打开文件并逐行查找关键字
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                    for line_number, line in enumerate(file, start=1):
                        if re.search(keyword, line):
                            text_name = os.path.basename(file_path).replace(".srt", "")
                            if text_name in adict.keys():
                                if keyword not in adict[text_name]:
                                    adict[text_name].append(keyword)
                            else:
                                adict[text_name] = [keyword]
    return adict

# 使用示例
keyword_list = ["blast from the past"]
directory = r"C:\CODE\cutvideo\raw\word_srt_text"
matches = search_keyword_in_files(keyword_list, directory)

# 格式化输出字典
formatted_matches = json.dumps(matches, indent=4, ensure_ascii=False)

# 读取现有的config.json文件
config_file_path = 'config.json'
with open(config_file_path, 'r', encoding='utf-8') as config_file:
    config_data = json.load(config_file)

# 更新config.json中的words部分
config_data["words"] = matches

# 将更新后的config_data写回config.json文件
with open(config_file_path, 'w', encoding='utf-8') as config_file:
    json.dump(config_data, config_file, indent=4, ensure_ascii=False)

print(f"Updated config.json with matches: {formatted_matches}")
