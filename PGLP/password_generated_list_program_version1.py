import random

number_list = [0,1,2,3,4,5,6,7,8,9]
big_character_list = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
small_character_list = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]   
sign_list = ["$","%","&","!","@","#"]

password_total_index_list = []

password_index_1 = random.choice(number_list)
password_index_2 = random.choice(number_list)
password_index_3 = random.choice(number_list)
password_index_4 = random.choice(big_character_list)
password_index_5 = random.choice(big_character_list)
password_index_6 = random.choice(big_character_list)
password_index_7 = random.choice(small_character_list)
password_index_8 = random.choice(small_character_list)
password_index_9 = random.choice(small_character_list)
password_index_10 = random.choice(sign_list)
password_index_11 = random.choice(sign_list)
password_index_12 = random.choice(sign_list)

password_total_index_list.append(password_index_1)
password_total_index_list.append(password_index_2)
password_total_index_list.append(password_index_3)
password_total_index_list.append(password_index_4)
password_total_index_list.append(password_index_5)
password_total_index_list.append(password_index_6)
password_total_index_list.append(password_index_7)
password_total_index_list.append(password_index_8)
password_total_index_list.append(password_index_9)
password_total_index_list.append(password_index_10)
password_total_index_list.append(password_index_11)
password_total_index_list.append(password_index_12)

random.shuffle(password_total_index_list)
password_total_index_list = tuple(password_total_index_list)

for i in password_total_index_list:
    print(i,end="")
