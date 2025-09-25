#random access file operation
f = open("data.txt","r")
print(f.read(7))
print("pointer at:",f.tell())
f.seek(0)
print(f.read(7))
f.close()

#reading data from file
f = open("data.txt","r")
print(f.read())
print(f.read(5))
f.close()

f = open("data.txt","w")
#write()--writes a single string to the file
f.write("hello,python!\n")
f.close()

#readline()--reads one line at a time
f = open("data.txt","r")
print(f.readline())  