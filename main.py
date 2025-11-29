def white_given_white(a, b):
    prob_white = 3/10
    
    if a == 1:
        prob_first = prob_white
        if b == 1:
            prob_second = prob_white
        else:
            prob_second = 1 - prob_white
        print(f"probability of second white given first white: {prob_second}")
    else:
        print("first ball is not white, condition does not apply")
        return 0

    prob_both = prob_first * prob_second
    return round(prob_both, 3)

print("check probability of drawing white balls with replacement: ")
print("is the first ball white?\n1.Yes\n2.No")
a = int(input("enter your choice: "))

print("is the second ball white?\n1.Yes\n2.No")
b = int(input("enter your choice: "))

print(f"The probability of both events happening is {white_given_white(a, b)}")