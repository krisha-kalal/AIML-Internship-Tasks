# read a json file
import os
import json

curr_dir = os.getcwd()
json_file_path = os.path.join(curr_dir, "sample.json")

file = open(json_file_path, "r")
data = json.load(file)

print(data)