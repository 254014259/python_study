import pandas as pd
from openpyxl import load_workbook #打开工作簿
from openpyxl.utils import column_index_from_string  # 核心：列字母转数字索引

def count_characters(excel_path, target_chars, target_column):

    # 转换列字母为数字索引
    col_index = column_index_from_string(target_column)

    # 获取所有Sheet名称
    sheets = pd.ExcelFile(excel_path).sheet_names

    # 初始化结果字典
    result_dict = {'Sheet名称': []}
    for char in target_chars:
        result_dict[f'"{char}"出现次数'] = []

    # 遍历每个Sheet
    for sheet_name in sheets:
        wb = load_workbook(excel_path, read_only=True)  # 只读模式节省内存
        ws = wb[sheet_name]

        # 初始化字符计数器
        char_count = {char: 0 for char in target_chars}


        # 遍历指定列的每一行
        for row in ws.iter_rows(min_col=col_index, max_col=col_index, values_only=True):
            cell_value = str(row[0]) if row[0] is not None else ''
            for char in target_chars:
                char_count[char] += cell_value.count(char)

        # 记录结果
        result_dict['Sheet名称'].append(sheet_name)
        for char in target_chars:
            result_dict[f'"{char}"出现次数'].append(char_count[char])
        wb.close()  # 显式关闭工作簿

    # 生成统计结果表
    result_df = pd.DataFrame(result_dict)
    print(result_df)
    with pd.ExcelWriter('统计结果.xlsx', engine='xlsxwriter') as writer:
        result_df.to_excel(writer, index=False)
        # 自动调整列宽
        worksheet = writer.sheets['Sheet1']
        for idx, col in enumerate(result_df.columns):
            max_len = max(result_df[col].astype(str).map(len).max(), len(col)) + 2
            worksheet.set_column(idx, idx, max_len)

    return result_df

if __name__ == '__main__':
    excel_path = '测试记录表.xlsx'  # excel名称
    target_chars = ['P', 'F', 'NP', 'Delay']  # 要统计的字符
    target_column = 'C'  # 目标列字母

    result = count_characters(excel_path, target_chars, target_column)
    print("统计完成！结果已保存到 统计结果.xlsx")

