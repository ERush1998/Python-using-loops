numberArray =[0]* 15
for index in range(15):
    numberArray[index] = int(input(f"Enter a number {index + 1}: "))

for number in numberArray:
        if (number % 2 == 0):
            print (str(number)+ " is even")
        else:
            print (str(number)+ " is odd")
