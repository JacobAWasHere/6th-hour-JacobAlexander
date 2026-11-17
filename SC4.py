#Name: Jacob Alexander
#Class: 6th Hour
#Assignment: SC4

#You have been transferred to a new team working on a mobile game that allows you to dress up a
#model and rate other models in a "Project Runway" style competition.

#They want to start prototyping the rating system and are asking you to make it.
#This prototype needs to allow the user to input the number of players, let each player rate
#a single model from 1 to 5, and then give the average score of all of the ratings.
count = 0
players = int(input("Pick a number of players: "))
for i in range(players):
    rating = int(input(f"Player {i + 1}, pick a rating 1-5 : "))
    if rating > 5:
        print(f"i said pick a number 1 - 5 . . . not {rating}, restart the whole thing and do it correctly this time")
        break
    else:
        count += rating

modelRating = count / players
if not rating > 5:
    print(f"this models rating is {modelRating}!")