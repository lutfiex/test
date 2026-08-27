for i in range(101):
    if i % 3 == 0 and i % 5 == 0:
      print("three-five")
    elif (i % 3 == 0 and i % 5 != 0):
      print("three")
    elif (i % 3 != 0 and i % 5 == 0):
      print("five")
    else:
      print(i)
              