#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("input/letters/starting_letter.txt", "r") as file:
    letter = file.read()

with open ("input/names/invited_names.txt", "r") as file:
    names = file.readlines()

    for name in names:
       ready_letter = letter.replace("[name]", name.strip())
       print(ready_letter)

       file_name = f"output/readytosend/{name.strip()}-letter.txt"
       file = open(file_name, "x")
       file.write(ready_letter)
