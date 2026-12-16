 # NO ARGUMENT AND NO RETURN

def check():
    num=int(input("ENTER A NUMBER:"))

    if(num%2==0):
        print("EVEN NUMBER")
    else:
        print("ODD NUMBER")

check()




# NO ARGUMENT AND WITH RETURN

def check():
    num=int(input("ENTER A NUMBER:"))

    if num%2==0:
        return "EVEN NUMBER"
    else:
        return "ODD NUMBER"
    
result=check()
print(result)


# WITH ARGUMENT AND WITH RETURN


def check(num):

    if num%2==0:

        return "EVEN NUMBER"
    else:

        return "ODD NUMBER"

num=int(input("ENTER A NUMBER:"))
result=check(num)
print(result)

# WITH ARGUMENT AND NO RETURN


def check(num):

    if num%2==0:

      print("EVEN NUMBER")
    else:

        print ("ODD NUMBER")

num=int(input("ENTER A NUMBER:"))
result=check(num)
result

    

       
