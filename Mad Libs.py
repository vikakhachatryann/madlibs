def short():
    noun = input('Type noun ')
    adjective = input('Type adjective ')
    adjective_2 = input('Type adjective ')
    color = input('Type color ')
    number = input('Type number ')
    measure_of_time = input('Type measure of time ')
    noun_2 = input('Type noun ')
    return noun, adjective, adjective_2, color, number, measure_of_time, noun_2

import random
noun, adjective, adjective_2, color, number, measure_of_time, noun_2 = short()
choice = random.randint(1,3)

if choice == 1:
    mode_of_transportation = input('Type mode of transportation ')
    part_of_the_body = input('Type part of the body ')
    verb = input('Type verb ')
    number_2 = input('Type number ')
    noun_3 = input('Type noun ')
    part_of_the_body_2 = input('Type part of the body ')
    noun_4 = input('Type noun ')
    adjective_3 = input('Type adjective ')
    silly_word = input('Type a silly word ')

    print(f'''
        It was about {number} {measure_of_time} ago when I arrived at the hospital in a {mode_of_transportation}.
        The hospital is a/an {adjective} place, there are a lot of {adjective_2} {noun} here.
        There are nurses here who have {color} {part_of_the_body}.
        If someone wants to come into my room I told them that they have to {verb} first.
        I've decorated my room with {number_2} {noun_2}.
        Today I talked to a doctor and they were wearing a {noun_3} on their {part_of_the_body_2}.
        I heard that all doctors {verb} {noun_4} every day for breakfast.
        The most {adjective_3} thing about being in the hospital is the {silly_word} {noun} !''')

elif choice == 2:
    name = input('''Type person's name ''')
    verb = input('Type verb ')
    animal = input('Type an animal ')
    verb_2 = input('Type verb ')
    verb_ing = input('Type verb (ending in -ing) ')
    adverb_ly = input('Type adverb (ending in -ly) ')
    silly_word = input('Type silly word ')

    print(f'''
        This weekend I am going camping with {name}.
        I packed my lantern, sleeping bag and {noun}. I am so {adjective} to {verb} in a tent.
        I am {adjective_2} we might see a(n) {animal}, I hear they're kind of dangerous.
        While we're camping, we are going to hike, fish, and {verb_2}.
        I have heard that the {color} lake is great for {verb_ing}.
        Then we will {adverb_ly} hike through the forest for {number} {measure_of_time}.
        If I see a {color} {animal} while hiking, I am going to bring it home as a pet!
        At night we will tell {number} {silly_word} stories and roast {noun_2} around the campfire!! ''')

elif choice == 3:
    name = input('''Type person's name ''')
    animal = input('Type an animal ')
    place = input('Type place ')
    magical_creature = input("Type magical creature (plural)")
    adjective_3 = input('Type adjective ')
    magical_creature_2 = input("Type magical creature (plural)")
    room = input("Type room in a house ")
    noun_plural_3 = input('Type noun(plural)')
    adjective_4 = input('Type adjective ')
    noun_plural_4 = input('Type noun(plural)')
    verb_ing = input('Type verb (ending in -ing) ')
    adjective_5 = input('Type adjective ')
    noun_5 = input('Type noun ')

    print(f'''
        Dear {name}, I am writing to you from a {adjective} castle in an enchanted forest.
        I found myself here one day after going for a ride on a {color} {animal} in {place}.
        There are {adjective_2} {magical_creature} and {adjective_3} {magical_creature_2} here!
        In the {room} there is a pool full of {noun}.
        I fall asleep each night on a {noun_2} of {noun_plural_3} and dream of {adjective_4} {noun_plural_4}.
        It feels as though I have lived here for {number} {measure_of_time}.
        I hope one day you can visit, although the only way to get here now is {verb_ing} on a {adjective_5} {noun_5}!! ''')