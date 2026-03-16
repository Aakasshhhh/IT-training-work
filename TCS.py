vehicles=200
wheels=540
for two in range(vehicles+1):
    four=vehicles-two
    if 2*two+4*four ==wheels:
        print("Two wheelers are:", two)
        print("Four wheelers are:", four)
        break
else:
    print("No solution found")
