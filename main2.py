weather_tupple = (0,1,1,0,0,1,0)
rainy = 0
sunny = 0

for i in range(7):
    if weather_tupple[i] == 0:
        rainy += 1
    else:
        sunny += 1

if rainy > sunny:
    print("It is a rainy weather")
else:
    print("It is a sunny weather")
