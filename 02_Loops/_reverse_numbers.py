o=int(input("Eṇnter a No:"))
 rev=0
 while o>0:
     digit=o%10
     rev=rev * 10 + digit
     o=o//10
 print("reverse=",rev)
