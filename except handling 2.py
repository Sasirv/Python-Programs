
class Error(Exception):
    pass
class dobException(Error):
    pass
age=int(input("Enter your age:"))
try:
    if age<=30:
        print("You are eligible for this job")
    else:
        raise dobException
except dobException:
    print("You are not eligible for this job")
  
