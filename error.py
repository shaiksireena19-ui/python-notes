#handling zero division error
try:
    x = 10/0
except zero division error:
    print("x cannot be divide by zero")
finally:
    print("program ended")

#multiple exceptions
try:
    num = int("abc")
    result = 10/0
except value error:
    print("invalid number")
except zero division error:
    print(cannot divide by zero")
finally:
    print("program ended")

#catch any exceptions
try:
    f = open("data.txt")
except exception as e:
    print("error":,e)
finally:
    print("file handling attempted")