import json
import yaml

with open('myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)

print("El valor del token es:", ourjson['token'])
print("El tiempo que queda antes de caducar es:", ourjson['expires_in'])