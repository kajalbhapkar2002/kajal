x=5
y="sonali"
print(x)
print(y)


# python casting 
x=str(5)
y=int(5)
z=float(5)
print(x)
print(y)
print(z)

# get the type of the variable
x=3.5
y="sonali"
print(type(x))
print(type(y))

#we can use single or double quoets

x="sonali"
y='sonali'
print(x)
print(y)

# many value to multipal variable
x,y,z="orange","berry","apple"
print(x)
print(y)
print(z)

#one value to multipal variable
x=y=z="orange"
print(x)
print(y)
print(z)

# unpack collection 
Books=["english","math","history","c language"]
A,B,C,D=Books
print(A)
print(B)
print(C)
print(D)

#PRINT FUNCTION

x="myself kajal" 
y=" jagdale"
print(x+y)

#to add number
 
x=4
y=5
print(4+5)

#global variables and the local variable
x="sonali"
def myname():

    x="sonali"
print("my name is",x)

