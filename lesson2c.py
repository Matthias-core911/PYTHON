# python dictionary 
person ={
    "First name" : "Matthias",
    "Last name"  : "Wambua" ,
    "Age" : 25 ,
    "colors" :[ "blue", "green"] ,
    "Salary" : 5000
}

# show output 
print(person)

# print age 
print(person["Age"])

# print salary 
print(person["Salary"])

# add new key value 
person["passport"] = "B008Hn"

# show output 
print(person)

# change age to 34 
person["Age"] = 34

# show output  
print(person)

# delete lastname 
del person["Last name"]

# show output
print(person)