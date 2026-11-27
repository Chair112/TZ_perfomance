"""
Взять value из value.json перенести в test.json
по id и сделать из получившегося словаря reportjson
"""
import json
import sys

def dict_file_tests(path_tests):
    with open( path_tests, 'r', encoding='utf-8') as f_tests:
        dict_tests = json.load(f_tests)
    return(dict_tests)

def dict_file_values(path_values):
    with open( path_values , 'r', encoding='utf-8') as f_values:
        dict_values = json.load(f_values)
    
    return(dict_values)


    
def main():   
    try:
        path_tests, path_values, path_report = map(str, sys.argv[1:4])
    except ValueError as e:     
        print(f"Ошибка: {e}")
            
    dict_values = dict_file_values(path_values)
    dict_tests = dict_file_tests(path_tests)
    
    value_map = {item['id']: item['value'] for item in dict_values['values']}

    def fill_values(tests_list):
        for test in tests_list:
            if test['id'] in  value_map:
                test['value'] = value_map[test['id']]
        
            if 'values' in test:
                fill_values(test['values'])
        
    fill_values(dict_tests['tests'])
    
    with open(path_report, 'w', encoding = 'utf-8') as report_json:
        json.dump(dict_tests, report_json, indent = 4)
    
if __name__ == "__main__":
    main()
