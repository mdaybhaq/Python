import getpass
print("Welcome to Bid Auction ! ")
a=int(input("How many people are in Bid Game : "))
bid_list=[]
for i in range(1,a+1):
    bid= getpass.getpass(f"Enter player {i} bidding amount : ")
    bid_list.append(bid)
winner=max(bid_list)
winner_index=bid_list.index(winner)
print(f"Player {winner_index} won with an bidding amount of {winner} !")

