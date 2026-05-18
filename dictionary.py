sen=input("Enter the sentence: ")
dict={"chocolate:icecream","KTM:Ducati"}
for word in sen:
    if word in dict:
        print(word)
    else:
        print(word,end="")