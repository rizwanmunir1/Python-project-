#Here we use the basic syntax of python 
print("Hello World")
print("Rizwan Munir")
print("*" * 10)
print("*" + "*")


#Here we use the variable in python 
name = "Rizwan Munir"    #string variable
price = 10               #intiger variable 
rating = 4.5             #float variable
is_active = True         #boloan variable
print(name)
print(rating)
print(price + rating)    #adding  a intiger and float variable
print(is_active)

#We check in a patient names john smith. He's 20 years old and is a new patient 
name = "John Smith"
age = 20 
is_new = True

#Getting input from the user
name = input("What is you name? ")
print("Hi " + name)

#practice challange 
name = input("What is your name? ")
color = input("what is your favorite color? ")
print(name + " likes " + color)

#Type Conversion
birth_year = input("Enter your Birth Year: ")
print(type(birth_year))
age = 2025 - int(birth_year)
print(type(birth_year))
print(type(age))
print(age)

#Ask a user their weight in pounds and convert it into kilogram and print that..
weight_lbs = input("Enter your weight in pounds: ")
weight_kg = float(weight_lbs) * 0.4535
print("Your weight in kilogram is: ",weight_kg)
print(type(weight_kg))