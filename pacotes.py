userReplay = input("Voce precisa enviar um pacote? (SIM ou NÃO)" )
if userReplay == "SIM":
    print("Podemos ajudá-lo a enviar o pacote!")
else:
    print("Volte quando precisar enviar um pacote!")

userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")
elif userReply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print("Here are {} copies.".format(copies))
else:
    print("Thank you, please come again.")
