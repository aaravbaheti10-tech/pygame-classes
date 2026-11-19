robloxinfo = {
    "launched" : "2006",
    "owner" : "David Baszucki",
    "type of app": "game",
    "platform info" : "game made for all types of people to play any type of game"
}
while True:
    print(robloxinfo)
    key = input("what do you want to change? ")
    if key == "exit":
        break
    new = input("enter new value: ")
    robloxinfo[key] = new
