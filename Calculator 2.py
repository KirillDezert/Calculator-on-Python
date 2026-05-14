n=int(input("Input first number: "))
n2=int(input("Input second number: "))
n3=int(input("Input third number: "))
op=input("Input the function: ")
op2=input("Input the second function: ")
if op=="+":
    print(n+n2+n3)
elif op=="-" and op2=="+":
    print(n-n2+n3)
elif op=="*" and op2=="-":
    print(n*n2-n3)
elif op=="*" and op2=="/":
    print(n*n2/n3)
else:
  while n!='+,-':
      print('Pleas input necessary numbers')
      n=int(input("Input first number: "))
n2=int(input("Input second number: "))
n3=int(input("Input third number: "))
op=input("Input the function: ")
op2=input("Input the second function: ")
if op=="+":
    print(n+n2+n3)
elif op=="-" and op2=="+":
    print(n-n2+n3)
elif op=="*" and op2=="-":
    print(n*n2-n3)
elif op=="*" and op2=="/":
    print(n*n2/n3)
input()