def area(a, b):
    """Принимает значения прямоугольника со сторонами a и b, возвращает его площадь a*b"""
    return a * b

def perimeter(a, b):
    """Принимает значения прямоугольника со сторонами a и b, возвращает его периметр 2(a+b)"""
    return 2*(a + b)
test_case=[10,20,30,40]
test_Case2=[14,18,22,26]
count=0
c=2
for i in range(0,4):
    a=area(5,c)
    if a!=test_case[i]:
        print("FAILURE IN AREA. ANSWER = ", test_case[i], "YOUR VALUE: ", a,"TEST_NUMBER: ", i)
    else:
        count+=1
    c+=2
c=2
for i in range(0,4):
    b=perimeter(5,c)
    if b!=test_Case2[i]:
        print("FAILURE IN perimeter. ANSWER = ", test_Case2[i], "YOUR VALUE: ", a,"TEST_NUMBER: ", i)
    else:
        count+=1
    c += 2
print("NUMBER OF SUCCESS TESTS:", count,"of","8")