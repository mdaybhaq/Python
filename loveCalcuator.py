def calculate_love_score(name1,name2):
    list1=name1.lower()+name2.lower()
    count=0
    count1=0
    for i in range (len(list1)):
        if list1[i] == "t" or list1[i]=="r" or list1[i]=="u" or list1[i]=="e":
            count+=1
    for i in range (len(list1)):
        if list1[i] == "l" or list1[i]=="o" or list1[i]=="v" or list1[i]=="e":
            count1+=1
    result = int(str(count) + str(count1))
    print(result)
calculate_love_score("Kanye West", "Kim Kardashian")


        