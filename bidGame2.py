import getpass #for taking secret entry from user without getting seen on screen when typing
import bidArt
print(bidArt.art)
print("Welcome to Bid Auction ! ")
a=int(input("How many people are in Bid Game : "))
bid_list={}
for i in range(1,a+1):
    name=getpass.getpass(f"Enter player{i} name : ")
    bid= int(getpass.getpass(f"Enter player {i} bidding amount : "))
    bid_list.update({name:bid})
winner=max(bid_list.values())
for key , value in bid_list.items():
    if value==winner:
        winner_name=key
        break

print(f" {winner_name} won with an bidding amount of {winner} !")

