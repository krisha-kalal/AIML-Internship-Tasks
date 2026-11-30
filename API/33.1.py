# write a json file
import os
import json

dict = {
    "name": "abcd",
    "contact_no": 9876543210
}

json_obj = json.dumps(dict, indent=4)
print(json_obj)

curr_dir = os.getcwd()
json_file_path = os.path.join(curr_dir, "data.json")

file = open(json_file_path, "w")
json.dump(dict, file, indent=4)