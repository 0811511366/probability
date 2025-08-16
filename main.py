import random
def pick_ball():
    balls=['Red','Green','Blue']
    result=random.choice(balls)
    pro=balls.count('Red')/len(balls)
    print(f"probability of picking a red ball is : {pro}")

    if result=='Red':
        print("You picked a red ball")

    else:
        print("You didn't pick a red ball")
res=pick_ball()
print(res)