import random

response_serious = ["Yes", "No", "Maybe", "Ask again later", "Definitely", "I don't think so"]
response_funny = ["Hmmmm maybeeee", "Yeah......no", "No way Jose!", "Yess duhhh.", "Ask me again after a coffee... or two.", "Girl stop overthinking.", "ig yeah"]

response_hindi_serious = ["Haa bilkul!", "Nahi aisa nahi lagta.", "Shayad se...", "Baad mein poocho.", "Pakka haa bhai!", "Mujhe toh lagta nahi hai."]
response_hindi_funny = ["Arey obvio haa!", "Haa haa, sacchi!", "Mera dimaag mat khao.... haa.", "Bhagwan bharose chhod do.", "Itna overthink mat kar!", "Nahi hi hoga shayad!"]

print("Welcome to the Magic 8 Ball!")

language = input("Choose your language (English/Hindi): ").lower()
mood = input("Now are we feeling serious or funny today? ").lower()

while True:
    question = input("Ask me any question or quit: ")

    if question.lower() == "quit":
        break
    if "hindi" in language:
        if "funny" in mood:
            print(random.choice(response_hindi_funny))
        else:
            print(random.choice(response_hindi_serious))
    else:
        if "funny" in mood:
            print(random.choice(response_funny))
        else:
            print(random.choice(response_serious))

print("Thanks for playing!")
