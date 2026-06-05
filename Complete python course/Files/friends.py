# Ak for 3 friends
friends = input("Enter 3 friends name : ").split(" ")

all_people = open("people.txt", "r")
nearby_friends = open("nearby_friends.txt", "w")

people_nearby = [people.strip() for people in all_people.readlines()]

for friend in friends:
    if friend in people_nearby:
        nearby_friends.write(f"{friend}\n")
        print(f"{friend} added to the nearby friends list.")

all_people.close()
nearby_friends.close()
