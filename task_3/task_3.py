import json

with open('test.json', 'r', encoding='utf-8') as f_test:
    dict_test = json.load(f_test)
    
with open('value.json', 'r', encoding='utf-8') as f_value:
    dict_value = json.load(f_value)