### File handling ###

# .txt file

import os

txt_file = open("Intermediate/file.txt", "r+")
#print(txt_file.read())
#print(txt_file.read(10))
#print(txt_file.writelines("\nY tambien me gusta tu hermana"))
#print(txt_file.readlines())
#for line in txt_file.readlines():
#    print(line)

# .json file

import json

json_file = open("Intermediate/file.json", "w+")

json_test = {
    "name" : "Nahuel",
    "surname" : "Gallardo",
    "age" : 24,
    "languages" : ["Python", "Java", "Javascript"],
    "anime" : "DemonSlayer"
}

json.dump(json_test, json_file, indent = 2)

json_file.close()

with open("Intermediate/file.json") as my_other_file:
    for line in my_other_file.readlines():
        print(line)

json_dict = json.load(open("Intermediate/file.json"))
print(json_dict)
print(type(json_dict))
print(json_dict["name"])
print(json_dict["name"] == "Gallardo")
json_dict["name"] = "Gallardo"
print(json_dict["name"] == "Gallardo")

## .csv file
import csv

csv_file = open("Intermediate/file.csv", "w+")

csv_writer = csv.writer(csv_file)
csv_writer.writerow(["name", "surname", "age", "language", "website"])
csv_writer.writerow(["nahuel", "Gallardo", 24, "Java", "https://bootlabpc.com/"])
csv_file.close()

## .xlsx file
# import xlrd #debe instalarse el modulo
#el manejo el muy similar al resto