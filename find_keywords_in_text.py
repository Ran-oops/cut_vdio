import os
import re
import json

def search_keyword_in_files(keyword_list, directory):
    adict = {}
    """
    key_dict = {"apple":[("linexxx","S01E01"), ("linexxx 22","S01E01")]
                "banana":[("linexxx 333","S01E01"), ("linexxx","S01E01")]
    }
    """
    key_dict = {}
    for keyword in keyword_list:
        print(f"=================keyword========: {keyword}")
        # 遍历目录下的所有文件
        for root, _, files in os.walk(directory):
            for file_name in files:
                file_path = os.path.join(root, file_name)
                # 打开文件并逐行查找关键字
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                    for line_number, line in enumerate(file, start=1):
                        if re.search(keyword, line):
                            text_name = os.path.basename(file_path).replace(".srt", "")
                            print(f"text_name: {os.path.basename(file_path)}") # S01E01
                            print(f"line: {line.strip()}")
                            line = line.strip()
                            if keyword not in key_dict.keys():
                                key_dict[keyword] = [(line, text_name)]
                            else:
                                key_dict[keyword].append((line, text_name))
                            if text_name in adict.keys():
                                if keyword not in adict[text_name]:
                                    adict[text_name].append(keyword)
                            else:
                                adict[text_name] = [keyword]
    print(f"adict==={adict}")

    #对key_dict进行操作
    # 创建新字典用于存储结果
    # 创建新字典用于存储排序结果
    sorted_key_dict = {}

    for key, value in key_dict.items():
        # 对value中的元组进行排序，按第一个元素的长度
        sorted_value = sorted(value, key=lambda x: len(x[0]))

        # 选取排序前三位的元素（如果元素数目少于三，则选取所有元素）
        sorted_key_dict[key] = sorted_value[:3]

    print("Sorted Key Dict:")
    print(sorted_key_dict)

    # 创建一个新的字典以元组中第二个元素作为key，字典中的key作为value列表
    final_dict = {}

    for key, tuples in sorted_key_dict.items():
        for tuple_ in tuples:
            second_element = tuple_[1]
            if second_element not in final_dict:
                final_dict[second_element] = []
            final_dict[second_element].append(key)

    print("Final Dict:")
    print(final_dict)

    # 创建一个新的字典以元组中第二个元素作为key，字典中的key作为value列表 final_dict = {} for key, tuples in sorted_key_dict.items(): for tuple_ in tuples: second_element = tuple_[1] if second_element not in final_dict: final_dict[second_element] = [] final_dict[second_element].append(key) print("Final Dict:"
    return final_dict

# 使用示例
# keyword_list = ['follow my lead', "more than happy", "all yours", "fall for it "]
keyword_list = ["generation", "betray", "brand", "vocal", "kettle", "famine", "anguish", "truly", "damage"]
# keyword_list = ["sham"]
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

# print(f"Updated config.json with matches: {formatted_matches}")
