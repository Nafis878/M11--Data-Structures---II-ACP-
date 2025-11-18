# Program to solve the circuit given

# Initialize variables with default values
a=1
b=0
c=0

# Computing all bitwise operations
aANDb = a & b
bXORc = b ^ c
bORc = b | c
g = bXORc & bORc

# Calculating final result
final = aANDb ^ g

# Printing final result
print("q = ",final)

# Program to check the right most set bit is a number
 
# function to find the
# rightmost set bit
def FirstSetBit(number):
 
    # Position and mask variable
    position = 1
    mask = 1
 
    while (not(number & mask)) :
 
        # left shift mask to check next bit
        mask = mask << 1
        position += 1
     
    return position
 
number = int(input("Enter number : "))
 
# function call
print("Position of the first set bit : ",FirstSetBit(number))

# Program to reverse all bits of a number
 
def reverseBits(number) :

	# Below variable will hold the reversed bit number 
    reversed = 0
     
    # While number is not 0
    while (number > 0) :
         
        # Shift reversed number to left
        reversed = reversed << 1
         
        # Check if last bit is 0 or 1
		# If 1 add it using OR operator else leave 
        if (number & 1 == 1) :
            reversed = reversed ^ 1
         
        # Right shift the orignal number
        number = number >> 1
         
    return reversed
     
number = int(input("Enter your number : "))
print("Number with reversed bits : ",reverseBits(number))

# Program to check if a number is power of 8

def powerOf8(number):
	
	# Variable i will denote the bit
	# that we are currently at
	bitPosition = 0
	mask = 1
	
	while (bitPosition <= 63):
		mask <<= bitPosition

		# If only set bit in n
		# is at position i
		if (mask == number):
			return True

		# Get to next valid bit position
		bitPosition += 3
		mask = 1

	return False

number = int(input("Enter your number : "))
if (powerOf8(number)):
	print("Yes ",number,"is power of 8")
else:
	print("No ",number,"is not power of 8")


# Program to find the longest consecutive 1's in binary representation of a number

def max1(number):

	# Initialize result
	count = 0

	# Count the number of iterations to reach number = 0.
	while (number!=0):
	
		# This operation reduces length
		# of every sequence of 1s by one.
		number = (number & (number << 1))

		count=count+1
	
	return count

number = int(input("Enter your number : "))
print("Longest consecutive 1's length : ",max1(number))


# Program to find all substring of a string

import math;

def printPowerSet(set,set_size):
	
	# Find total elements possible in the power set
	pow_set_size = (int) (math.pow(2, set_size));
	counter = 0;
	j = 0;
	
	for counter in range(0, pow_set_size):
		for j in range(0, set_size):
			
			# Check if jth bit in the counter is set If set then print jth element from set
			if((counter & (1 << j)) > 0):
				print(set[j], end = "");
		print("");

str = input("Enter string : ")
printPowerSet(str, len(str));


