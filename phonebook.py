
dictionary1 = {"11111111111" : "Amal" , "222222222222" : "Mohammed" , "33333333333" : "Khadijah" , "44444444444" : "Abdullah" , "55555555555" : "Rawan" , "66666666666" : "Faisal" , "77777777777" : "Layla" }
def is_valid_number(s):
    count = 0
    for char in s:
        count += 1
        if count != 3 :
            return False
    for char in s:
        if char < "0" or char > "9":
            return False
    return True
def search_by_number():
    num= input("Please enter your number: ")
    if is_valid_number(num):
        for num in dictionary1:
            if num == num:
                print(dictionary1[num])
                return
        print("Sorry, the number is not found")
    else:
        print("Sorry, the number you entered is invalid")

def search_by_name():
    name = input("Please enter your name: ")
    for number, owner  in dictionary1.items() :
        print(number)
        return
    print("Sorry, the name is not found")
def add_new_contact():
    new_name = input("Please enter your name: ")
    new_number = input("Please enter your number: ")
    if is_valid_number(new_number):
        dictionary1[new_number] = new_name
        print("New contact added successfully")
    else:
        print("Sorry, the number you entered is invalid")

search_by_number()
search_by_name()
add_new_contact()