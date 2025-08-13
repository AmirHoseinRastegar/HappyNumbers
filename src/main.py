def happyNumber(n: int) :
    '''
       takes a number and checks if its a happy number or not
       a happy number is a number that first number **2 plus second
       number **2 is equal to 1
    '''
    steps=[]
    seen = set()
    while n!=1 and n not in seen:
        seen.add(n)
        n= sum(int(i) ** 2 for i in str(n))
        steps.append(n)
        print(n)
    steps.append(n)
    return (steps, n==1) 