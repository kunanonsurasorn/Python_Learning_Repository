import random

i = 0

number_list = list()
number_list_len = len(number_list)
selected_numberlist_len = int(input("Enter the size of the number list: "))
number_list_len = selected_numberlist_len 

while len(number_list) < number_list_len:
    random_number = random.randint(0,9)
    number_list.append(random_number)
    i = i + 1

number_one_list = list()
number_two_list = list()
number_three_list = list()
number_four_list = list()
number_five_list = list()
number_six_list = list()
number_seven_list = list()
number_eight_list = list()
number_nine_list = list()
number_zero_list = list()

for i in number_list:
    if number_list[i] == 1:
        number_one_list.append(number_list[i])
    elif number_list[i] == 2:
        number_two_list.append(number_list[i])
    elif number_list[i] == 3:
        number_three_list.append(number_list[i])
    elif number_list[i] == 4:
        number_four_list.append(number_list[i])
    elif number_list[i] == 5:
        number_five_list.append(number_list[i])
    elif number_list[i] == 6:
        number_six_list.append(number_list[i])
    elif number_list[i] == 7:
        number_seven_list.append(number_list[i])
    elif number_list[i] == 8:
        number_eight_list.append(number_list[i])
    elif number_list[i] == 9:
        number_nine_list.append(number_list[i])
    elif number_list[i] == 0:
        number_zero_list.append(number_list[i])

print("The Count of 1 in the list is (are) :",len(number_one_list),"List of the number :",number_one_list)
print("The Count of 2 in the list is (are) :",len(number_two_list),"List of the number :",number_two_list)
print("The Count of 3 in the list is (are) :",len(number_three_list),"List of the number :",number_three_list)
print("The Count of 4 in the list is (are) :",len(number_four_list),"List of the number :",number_four_list)
print("The Count of 5 in the list is (are) :",len(number_five_list),"List of the number :",number_five_list)
print("The Count of 6 in the list is (are) :",len(number_six_list),"List of the number :",number_six_list)
print("The Count of 7 in the list is (are) :",len(number_seven_list),"List of the number :",number_seven_list)
print("The Count of 8 in the list is (are) :",len(number_eight_list),"List of the number :",number_eight_list)
print("The Count of 9 in the list is (are) :",len(number_nine_list),"List of the number :",number_nine_list)
print("The Count of 0 in the list is (are) :",len(number_zero_list),"List of the number :",number_zero_list)