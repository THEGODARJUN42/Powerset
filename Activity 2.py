def totalFlips(Number1, Number2):

    flips = 0

    while(Number1 > 0 or Number2> 0):
        t1 = (Number1 & 1)
        t2 = (Number2 & 1)
        if(t1 != t2):
            flips += 1

        Number1 = Number1>>1
        Number2 = Number2>>1

    return flips 

Number1 = int(input("Enter first number"))
Number2 = int(input("Enter second number" ))
print("/nNumber of flips needed :", totalFlips(Number1, Number2))