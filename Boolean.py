#Boolean (True/False)
bool1 = 5 > 3 #True
bool2 = 5 < 3 #False
bool3 = 5 == 5 #True
bool4 = 5 != 4 #True
print(bool1, bool2, bool3, bool4)

print()

#relational and boolean expression/operator logika
#And
and1 = (5>3) and (5<7) #true and true -> true
and2 = (7<9) and (9>10) #true and false -> false
and3 = (10<9) and (9>7) #false and true -> false
and4 = (10<1) and (10>19) #false and false -> false
print(and1, and2, and3, and4)
#Or
or1 = (9 == 9) or (9>6) #true or true -> true
or2 = (9<10) or (9 != 9) #true or false -> true
or3 = (10>20) or (2>1) #false or true -> true
or4 = (7>9) or (6>7) #false or false -> false
print(or1, or2, or3, or4)

print()

#boolean with if
umur = 18 
if umur >= 17:
    print("boleh")
else:
    print("ga boleh")


# = -> isi nilai
# == -> perbandingan