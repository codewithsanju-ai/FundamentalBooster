print("welcome  to the pattern generator and number analyzer ")
print("select the option")
print("1.generate a pattren")
print("2.analyze a number")
print("3.exit")
print("select the choice form above list")
choice=int(input("enter the choice"))

match choice:
    case 1:
        n=int(input("enter the line for print the star"))    
        for i in range(1, n+1):
         for j in range(i):
          print("*", end=" ")
         print()
    case 2:
     start=int(input("enter the start number"))
     last=int(input("enter the last number"))
     sum=0

     for i in range(start,last+1):
       if i % 2 == 0:
         print(f"{i} is a even number ") 
       else:
         print(f"{i} is a odd number")

       sum=sum+i  
     print("sum of all number is",sum)

    case _:
     print("invalid error")