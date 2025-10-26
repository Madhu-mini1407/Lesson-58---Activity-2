numLarge = int(input("Enter Largest number :"))
numSmall = int(input("Enter Smallest number :"))

while(numSmall):
    numStore = numSmall
    numSmall = numLarge % numSmall
    numLarge = numStore

print("HCF is : ", numLarge)