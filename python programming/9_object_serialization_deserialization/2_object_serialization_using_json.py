import json

employee_information = {
    "name":"sham",
    "age":35,
    "salary":1000.0,
    "is_married" : True,
     "isHavingGF" : None
}

# serialize python dict object to json string
json_string = json.dumps(employee_information, indent = 4, sort_keys=True)
print(json_string)

# serialize python dict object to json file
with open("emp.json","w") as file:
    json.dump(employee_information,file)
print("open emp.json to see data")
print()

# convert json string into the python dict object
python_dict_object = json.loads(json_string)
print(python_dict_object)
print()

for key, value in python_dict_object.items():
    print(key ," : ", value) 
print()

# convert json file into the python dict object
with open("emp.json","r") as file:
    employee_dict_object = json.load(file)

print(type(employee_dict_object))
print()
print(employee_dict_object)
print()
for key, value in employee_dict_object.items():
    print(key ," : ", value) 
