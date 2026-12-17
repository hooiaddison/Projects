"""
DSC 20 Fall 2026 Homework 04
Name: Addison Hooi
TSN: 200453816
Source: google gemini: explain sorted() in reverse order, 
using filter and lambda vs map and lambda vs filter and map 
vs filter and map and lambda 
"""

# Question 1
def know_plant(path):
    """
    ##############################################################
    # Arg: path: a file path to txt file 
    Return: the function will return a dictioray with the name of the plant
    as the key and the property as the values as a list #
    ##############################################################

    >>> know_plant('files/diary01.txt')
    {'Harrada': ['Paralyze', 'Silence']}
    >>> know_plant('files/diary02.txt')
    {'Harrada': ['Paralyze'], 'Flame Stalk': ['Invisibility']}

    # Add at least 3 doctests below here #
    >>> know_plant('files/diary03.txt')
    {}
    >>> know_plant('files/diary04.txt')
    {'Harrada': ['Paralyze', 'Silence'], 'Flame Stalk': ['Invisibility']}
    >>> know_plant('files/diary05.txt')
    {'Harrada': ['Paralyze'], 'Flame Stalk': ['Invisibility']}
    """
    # YOUR CODE GOES HERE #
    flowers = {}
    
    with open(path, "r") as file:
        lines = file.readlines()
        
    start = lines.index("Experiment Results:\n") + 1
    end = start

    while lines[end].strip().lower() != "end":
        end += 1
    loc = 2
    for line in lines[start:end]:
        parts = line.strip().replace("?", ",").split(",")
        plant = parts[0].strip()
        name = parts[loc].strip()

        if plant not in flowers:
            flowers[plant] = []

        flowers[plant].append(name)

    return flowers


# Question 2
def create_potion(plants, path):
    """
    ##############################################################
    # Arg: plants: a dictionay with plant names as keys and list of 
    properties as the values 
    path: is a file path to a txt file that will be written to
    Return: the funtion will write to the file the names of the plant, 
    under the names will be "Poison" if more than two plants have a "paralyze"
    property, else "Potion" is written. the last line of the file will
    list all the properties in the dictionary with no repeats seperated 
    by commas. if the dictionary is empty, "No Output" is written in the 
    file #
    ##############################################################

    >>> dict1 = {'Harrada': ['Paralyze', 'Silence']}
    >>> create_potion(dict1, "files/potion1.txt")
    >>> with open("files/potion1.txt", 'r') as f:
    ...     for l in f:
    ...         print(l.strip())
    Harrada
    Potion
    Paralyze,Silence
    >>> dict2 = {'Harrada': ['Paralyze'], 'Flame Stalk': ['Paralyze'],\
    'Stone Flower': ['Paralyze']}
    >>> create_potion(dict2, "files/potion2.txt")
    >>> with open("files/potion2.txt", 'r') as f:
    ...     for l in f:
    ...         print(l.strip())
    Harrada
    Flame Stalk
    Stone Flower
    Poison
    Paralyze

    # Add at least 3 doctests below here #
    >>> dict3 = {'Harrada': ['Paralyze', 'Silence'], \
    'Stone Flower': ['Paralyze']}
    >>> create_potion(dict3, "files/potion3.txt")
    >>> with open("files/potion3.txt", 'r') as f:
    ...     for l in f:
    ...         print(l.strip())
    Harrada
    Stone Flower
    Potion
    Paralyze,Silence

    >>> dict4 = {}
    >>> create_potion(dict4, "files/potion4empty.txt")
    >>> with open("files/potion4empty.txt", 'r') as f:
    ...     for l in f:
    ...         print(l.strip())
    No Output

    >>> dict5 = {'Harrada': ['Silence'], 'Flame Stalk': ['Silence'], \
    'Stone Flower': ['Silence']}
    >>> create_potion(dict5, "files/potion5.txt")
    >>> with open("files/potion5.txt", 'r') as f:
    ...     for l in f:
    ...         print(l.strip())
    Harrada
    Flame Stalk
    Stone Flower
    Potion
    Silence
    """
    # YOUR CODE GOES HERE #
    flowers = []
    poison = 0
    poison_min = 2

    if len(plants) == 0:
        with open(path, "w") as file:
            file.write("No Output")
        return

    for key, value in plants.items():
        if "Paralyze" in value:
            poison += 1

        for property in value:
            if property not in flowers:
                flowers.append(property)

    with open(path, "w") as file:
        for name in plants:
            file.write(name + "\n")

        if poison > poison_min: 
            file.write("Poison\n")
        else:
            file.write("Potion\n")
        file.write(",".join(flowers))
    return

# Question 3
def potion_name(plants):
    """
    ##############################################################
    # Arg: plants: a list of tuples as (name, color, price). name and color
    are both strings and price is an int
    Returns: the funtion will only take the plants with a price less than 20.
    if the number of plants that pass the price check is even, then the 
    function will take the firest three characters of each plant name and 
    return it as a string. If the number of plants that pass the price check
    is odd, then the function will return the last three characters of each
    plant name and return it as a string. the function will also use 
    lambda/map/filter without any explicit loops or comprehension and use 
    assert statmetns for the input (list comprehension allowed for assert).#
    ##############################################################

    >>> input_1 = [('Harrada', 'yellow', 19), ('Flame Stalk', 'red', 13), \
    ('Stone Flower', 'gray', 32), ('Crystal Snowflake', 'blue', 48), \
    ('Foxglove', 'pink', 20), ('Dangerous Nightshade', 'purple', 18)]
    >>> potion_name(input_1)
    'Adaalkade'

    >>> input_2 = [('White Snakeroot', 'white', 19), \
    ('Bitter Hogweed', 'black', 13)]
    >>> potion_name(input_2)
    'Whibit'

    >>> input_3 = []
    >>> potion_name(input_3)
    ''

    # Add at least 3 doctests below here #
    >>> input_4 = [('White Snakeroot', 'white', 19), \
    ('Bitter Hogweed', 'black', 13), ('Dangerous Nightshade', 'purple', 18)]
    >>> potion_name(input_4)
    'Ooteedade'

    >>> input_5 = [('Stone Flower', 'gray', 32)]
    >>> potion_name(input_5)
    ''
    >>> input_6 = [('Crystal Snowflake', 18)]
    >>> potion_name(input_6)
    Traceback (most recent call last):
    ...
    AssertionError
    """
    # YOUR CODE GOES HERE #
    assert isinstance(plants, list)
    assert all(isinstance(item, tuple) and len(item) == 3 
        for item in plants )
    loc = 2
    max_price = 20
    afford = list(filter(lambda item: item[loc] < max_price, plants))
    even = 2
    if len(afford) % even == 0:
        loc = 3
        name = "".join(map(lambda item: item[0][:loc], afford))
    else:
        loc = -3
        name = "".join(map(lambda item: item[0][loc:], afford))

    return name.capitalize()


# Question 4
def trade(potions, prices, consumer_list):
    """
    ##############################################################
    # Arg: 
    potions: list of strings 
    prices: list of positive int, same len as potions
    consumer_list : list of strings, potions demaned by consumer

    return: the function will return the combonation of the two 
    most expansive potions that the consumer wants. each potion can only 
    be purchased once. #
    ##############################################################

    >>> trade(['health', 'magic'], [10, 10], ['health', 'magic'])
    20
    >>> trade(['health', 'magic', 'large_health'], [10, 20, 30], \
    ['health', 'large_health', 'magic'])
    50
    >>> trade(['health', 'magic', 'large_health', 'large_magic'],\
    [5, 10, 15, 20], ['magic', 'health', 'large_health'])
    25

    # Add at least 3 doctests below here #
    >>> trade([], [], [])
    0

    >>> trade(['health', 'magic'], [5, 5, 5,], \
    ['magic', 'health', 'large_health'])
    Traceback (most recent call last):
    ...
    AssertionError

    >>> trade(['health', 'magic', 'large_health', 'large_magic', 'strength'],\
    [5, 10, 15, 20, 55], ['magic', 'health', 'large_health', 'strength'])
    70
    """
    # YOUR CODE GOES HERE #
    assert (isinstance(potions, list) 
        and all(isinstance(item, str) for item in potions))
    assert (isinstance(prices, list) 
            and all(isinstance(item, int) for item in prices))
    assert (isinstance(consumer_list, list) 
            and all(isinstance(item, str) for item in consumer_list))
    assert len(potions) == len(prices)

    want = list(filter(
        lambda item: item[0] in consumer_list, zip(potions, prices)))
    
    sort_price = sorted(map(lambda item: item[1], want), reverse = True)
    loc = 2
    return sum(sort_price[:loc])

# Question 5
def potion_magic(potions, operations):
    """
    ##############################################################
    # Arg:
    potions: list of strings 
    operations: is of strings, 'mix', 'reduce', or 'eliminate'
    return: the function will use the operation and exicute in order.
    use assert statments to check inputs. fill a dict of 
    {name: lambda funtion}

    ##############################################################

    >>> potion_magic("incorrect input", ['mix'])
    Traceback (most recent call last):
    ...
    AssertionError

    >>> potion_magic(['health', 'magic'], ['eliminate', 'reduce'])
    ['hea', 'mag']
    >>> potion_magic(['health_large_potion', 'health'], ['eliminate', 'mix'])
    'htlaeh'

    # Add at least 3 doctests below here #
    >>> potion_magic([], [])
    Traceback (most recent call last):
    ...
    AssertionError

    >>> potion_magic(['health'], ['mix'])
    'htlaeh'
    
    >>> potion_magic(['health_large_potion', 'health', 'magic'], \
    ['reduce', 'eliminate', 'mix'])
    'gamaehaeh'
    """

    # TODO: Fill out the lambda functions as dictionary values
    # Break lines if go past 79 characters
    op_dict = {
        'mix': lambda lst: ''.join(lst)[::-1],
        'reduce': lambda lst: list(map(lambda name: name[:3], lst)),
        'eliminate': lambda lst: list(filter(
                                    lambda name: len(name) <=6, lst))
    }

    # YOUR CODE GOES HERE #
    assert isinstance(potions, list) and len(potions) > 0 
    assert all(isinstance(name, str) for name in potions)
    assert isinstance(operations, list) and len(operations) > 0
    assert all(operation in op_dict for operation in operations)
    assert 'mix' not in operations[:-1]

    result = potions

    for operation in operations:
        result = op_dict[operation](result)
    return result
