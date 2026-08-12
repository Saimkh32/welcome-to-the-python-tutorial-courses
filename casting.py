# casting in python

a = 1 
print(type(a))

b = "1"
print(type(b))

c = int(b)
print(type(c))

print(a+int(b))

# # all string can't be caste into numerical
# name = "Madhav"
# newname =int(name)

# # all numerical types can be caste into string
# mynum = 26
# mynum2 = str(mynum)
# print(type(mynum2))

f1 = 22.56
f2 = int(f1)
print(f2)
print(type(f2))

# in1 = 26
# print(type(float(in1)))

# implicit type casting
var1 = 10    # integer number
var2 = 15.5     # float number
print(var1+var2)
var3 = (var1+var2)
print(type(var3))

# Explicit data type
int_num = 101
str_num = str(int_num)
print((type(str_num)))

a1 = bool(1)
print(a1)
print(type(a1))
