numbers = [1,2,3,8,90,101,1090,909,10001,1009,1008] #job is to print out largest number which is 10001 in this case

largest = numbers[0]
for num in numbers:
    if num > largest:  #if number is more then the largest 
        largest = num  #largest changes value to the next biggest number till there isnt a bigger one left

print("The largest number is:", largest)  #outcome: 10001
