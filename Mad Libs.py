import random

def get_word(prompt):
    value = input(prompt)
    while value.strip() == "" or any(char.isdigit() for char in value):
        print("Error: please enter a valid word (no numbers)")
        value = input(prompt)
    return value

def get_number(prompt):
    value = input(prompt)
    while not value.isdigit():
        print("Error: please enter a valid number")
        value = input(prompt)
    return value

choice = input('Choose template 1, 2, 3 or 0 for random: ')

while not choice.isdigit():
    print('Error: please enter a number')
    choice = input('Choose template (1, 2, 3) or 0 for random: ')

if int(choice) == 0:
    choice = random.randint(1, 3)

if int(choice) == 1:
    noun = get_word('Type noun: ')
    adjective = get_word('Type adjective: ')
    adjective_2 = get_word('Type adjective: ')
    color = get_word('Type color: ')
    number = get_number('Type number: ')
    measure_of_time = get_word('Type measure of time: ')
    noun_2 = get_word('Type noun: ')
    mode_of_transportation = get_word('Type mode of transportation: ')
    part_of_the_body = get_word('Type part of the body: ')
    verb = get_word('Type verb: ')
    number_2 = get_number('Type number: ')
    noun_3 = get_word('Type noun: ')
    part_of_the_body_2 = get_word('Type part of the body: ')
    noun_4 = get_word('Type noun: ')
    adjective_3 = get_word('Type adjective: ')
    silly_word = get_word('Type a silly word: ')

    print(f"""
It was about {number} {measure_of_time} ago when I arrived at the hospital in a {mode_of_transportation}.
The hospital is a {adjective} place, there are a lot of {adjective_2} {noun} here.
There are nurses here who have {color} {part_of_the_body}.
If someone wants to come into my room I told them that they have to {verb} first.
I've decorated my room with {number_2} {noun_2}.
Today I talked to a doctor and they were wearing a {noun_3} on their {part_of_the_body_2}.
I heard that all doctors {verb} {noun_4} every day for breakfast.
The most {adjective_3} thing about being in the hospital is the {silly_word} {noun}!
""")

elif int(choice) == 2:
    name = get_word("Type person's name: ")
    noun = get_word('Type noun: ')
    adjective = get_word('Type adjective: ')
    adjective_2 = get_word('Type adjective: ')
    verb = get_word('Type verb: ')
    animal = get_word('Type an animal: ')
    verb_2 = get_word('Type verb: ')
    verb_ing = get_word('Type verb (-ing): ')
    adverb_ly = get_word('Type adverb (-ly): ')
    color = get_word('Type color: ')
    number = get_number('Type number: ')
    measure_of_time = get_word('Type measure of time: ')
    silly_word = get_word('Type silly word: ')
    noun_2 = get_word('Type noun: ')

    print(f"""
This weekend I am going camping with {name}.
I packed my lantern, sleeping bag and {noun}. I am so {adjective} to {verb} in a tent.
I am {adjective_2} we might see a {animal}, I hear they're kind of dangerous.
While we're camping, we are going to hike, fish, and {verb_2}.
I have heard that the {color} lake is great for {verb_ing}.
Then we will {adverb_ly} hike through the forest for {number} {measure_of_time}.
If I see a {color} {animal} while hiking, I am going to bring it home as a pet!
At night we will tell {number} {silly_word} stories and roast {noun_2} around the campfire!!
""")

elif int(choice) == 3:
    name = get_word("Type person's name: ")
    adjective = get_word('Type adjective: ')
    color = get_word('Type color: ')
    animal = get_word('Type an animal: ')
    place = get_word('Type place: ')
    adjective_2 = get_word('Type adjective: ')
    magical_creature = get_word("Type magical creature (plural): ")
    adjective_3 = get_word('Type adjective: ')
    magical_creature_2 = get_word("Type magical creature (plural): ")
    room = get_word("Type room in a house: ")
    noun = get_word('Type noun: ')
    noun_2 = get_word('Type noun: ')
    noun_plural_3 = get_word('Type noun (plural): ')
    adjective_4 = get_word('Type adjective: ')
    noun_plural_4 = get_word('Type noun (plural): ')
    number = get_number('Type number: ')
    measure_of_time = get_word('Type measure of time: ')
    verb_ing = get_word('Type verb (-ing): ')
    adjective_5 = get_word('Type adjective: ')
    noun_5 = get_word('Type noun: ')

    print(f"""
Dear {name}, I am writing to you from a {adjective} castle in an enchanted forest.
I found myself here one day after going for a ride on a {color} {animal} in {place}.
There are {adjective_2} {magical_creature} and {adjective_3} {magical_creature_2} here!
In the {room} there is a pool full of {noun}.
I fall asleep each night on a {noun_2} of {noun_plural_3} and dream of {adjective_4} {noun_plural_4}.
It feels as though I have lived here for {number} {measure_of_time}.
I hope one day you can visit, although the only way to get here now is {verb_ing} on a {adjective_5} {noun_5}!!
""")

else:
    print('Invalid choice')