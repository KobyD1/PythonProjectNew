email = input("Please define your email:")
if ("@" in email) and ("." in email):
    print ("Valid mail found")

else:
    print ("Invalid mail found")

index_1 = email.index("@")
index_2 = email.index(".")

if index_1<index_2:
    print ("Valid mail found by position")

else:
    print ("Invalid mail found position")

