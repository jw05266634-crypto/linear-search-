list = [41, 54, 60, 65, 77]

#defines item that's being searched for
searchterm = 77

#defines found as fale
found = False

#Searches through list 1 by 1 until value is found
for x in range(len(list)):

    if (searchterm == list[x]):
        found = True
    else:
         found = False

    if found == True:
        print("found data item")
       
