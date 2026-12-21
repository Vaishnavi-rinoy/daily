phonebook={}
q="x"
print(phonebook)
print(1,"add new contact")
print(2,"delete an existing contact")
print(3,"serach for a contact ")
print(4,"edit an existing contact ")
print(5,"to exit")
x=int(input("enter the index number of function to be performed "))
while (q=="x"):
    if x==1:
       n=input("enter the name ")
       c=int(input("enter the contact number "))
       if (n in phonebook.key() or c in phonebook.value()):
          print ("contact already exist")
       else:  
         phonebook[n]=c
    elif x==2:
        d=input("enter the name to be deleted ")
        if (d not in phonebook.key()):
           print(" print contact do not exist")
        else:
         del(phonebook[d])
    elif x==3:
        s=input("enter the name to search ")
        if (s not in phonebook.key() ):
           print ("contact not found ")
        else:
           phonebook[s]
    elif x==4:
       q1=input("do you to be change the name " )
       while q1=="yes":
          q2=input("enter the old name ")
          if q2 in phonebook.key():
             q3=input("enter the new name ")
             number=phonebook[q2]
             del phonebook[q2]
             phonebook[q3]=number 
       while q1=="no":
          q4=input("enter the name ")
          q5=input("enter the new number ")
          phonebook[q4]=q5
    else:
      exit       

          
                   