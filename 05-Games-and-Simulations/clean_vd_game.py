def move(state, direction):
    state = list(state)
    check_qualifications(state,direction)
    list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below = required_indices(state)

    if direction == "right":
        move_right(state)

    elif direction == "left":
        move_left(state)
        
    elif direction == "up":
        move_up(state)
    
    elif direction == "down":
        move_down(state)

    # state got updated by movement -> 
    possibilites = find_possibilities(state)

    return tuple(state), possibilites

def check_qualifications(state, direction):
    # validity checks
   
    if (len(state)) == 0 or len(state[0]) == 0:
        raise Warning("Please choose sensible dimensions.")
    
    # length of tuple elements are equal
    len_of_lines = [len(line) for line in state]
    if not all(ele == len_of_lines[0] for ele in len_of_lines):
        raise Warning('Not all lines are the same length you know!')
    
    # 1 player only
    o_count = 0
    for line in state:
        o_count += line.count('o') 
        if o_count > 1:
            raise Warning("Only one player allowed!")
        
     # at least 1 player
    if o_count == 0: 
        raise Warning("Hey, you don't have any player!")
    
    # valid characters only
    allowed_characters = {' ', '#', 'o'}

    for line in state:
        for char in line:
            if char not in allowed_characters:
                raise Warning

   
    direction_poss = ['left', 'right', 'up', 'down']
    if not isinstance(direction,str) or direction not in direction_poss:
        raise Warning("This direction is not valid!")

def required_indices(state):
    list_with_player_string = [line for line in state if 'o' in line]
    #this is the player's line itself '#   o ##'
    player_string = list_with_player_string[0]
    i_player_line = state.index(player_string)
    i_player = player_string.find('o')

    current_line = state[i_player_line]
    line = list(player_string) # looks like: ['#', ' ', ' ', ' ', 'o', ' ', '#', '#']
    #player index
    i_player = player_string.find('o')

    #updating indices for player if they moved in those directions
    i_right = i_player + 1
    i_left = i_player -1
    i_line_above = i_player_line - 1
    i_line_below = i_player_line + 1
    return (list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below)

def move_right(state): #updates state as well
    list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below = required_indices(state)
    if current_line[i_right] != '#':
        line[i_right] = 'o' 
        line[i_player] = ' '
        current_line = ''.join(line) #looks like: '#   o ##'

            #update state and player position
        state[i_player_line] = current_line
    else: 
        raise Warning("No, to your right is a rock.")

def move_left(state):
    list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below = required_indices(state)

    if current_line[i_left] != '#':
        line[i_left] = 'o'
        line[i_player] = ' '
        current_line = ''.join(line) #looks like: '#   o ##'

        #update state and player position
        state[i_player_line] = current_line
        i_player -= 1
        return state
    else:
        raise Warning("No, to your left is a rock.")
   
def move_up(state):
    list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below = required_indices(state)
    if i_player_line -1 >= 0 and state[i_line_above][i_player]!= '#':
        above = list(state[i_line_above])
        above[i_player] = 'o'
        new_line_above = ''.join(above)
        state[i_line_above] = new_line_above

        line = list(player_string)
        line[i_player] = ' '
        state[i_player_line] = ''.join(line)
        i_player_line = i_line_above
        return state
    else: 
        raise Warning("No, you can't go up, there is a rock.")
    
def move_down(state):
    list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below = required_indices(state)
    if i_player_line +1 < len(state) and state[i_line_below][i_player]!= '#':
        below = list(state[i_line_below])
        below[i_player] = 'o'
        new_line_below = ''.join(below)
        state[i_line_below] = new_line_below

        line[i_player] = ' '
        state[list_with_player_string] = ''.join(line)
        i_player_line = i_line_below
        return state

    else: 
        raise Warning("No, you can't go down, there is a rock.")

def find_possibilities(state):
    list_with_player_string, current_line, player_string, line, i_player_line, i_player, i_right, i_left, i_line_above, i_line_below = required_indices(state)

    i_right = i_player + 1
    i_left = i_player -1
    i_line_above = i_player_line - 1
    i_line_below = i_player_line + 1
    #the possible directions ;_; 
    possibilities = []

    number_of_lines = len(state)

    #down
    if i_line_below < number_of_lines and state[i_line_below][i_player]!= '#':
        possibilities.append('down')
    #up
    if i_line_above < number_of_lines and state[i_line_above][i_player] != '#':
        possibilities.append('up')
    #right
    if i_right < len(player_string) and player_string[i_right] != '#':
        possibilities.append('right')
    #left
    if i_left < len(player_string) and player_string[i_left] != '#':
        possibilities.append('left')

    # for ele in state:
    #     # print(ele, end ='\n')
    return tuple(sorted(possibilities))




if __name__ == '__main__':
    s1 = (
        "#####   ",
        "###    #",
        "#   o ##",
        "   #####"
    )
    s2 = move(s1, "right")

    print(f"S2\n\n{s2}")
    print("\n".join(s1),"\n_________")
    print("\n".join(s2[0]))
    print(f"\nPossible Moves: {s2[1]}\n")


    s3 = move(s1, "left")

    print(f"S3\n\n{s3}")
    print("\n".join(s1),"\n_________")
    print("\n".join(s3[0]))
    print(f"\nPossible Moves: {s3[1]}\n")

    s4 = move(s3[0], "left")

    print(f"S4\n\n{s4}")
    print("\n".join(s1),"\n_________")
    print("\n".join(s4[0]))
    print(f"\nPossible Moves: {s4[1]}\n")

    state = (
                "#####   ",
                "###    #",
                "#   o ##",
                "   #####"
            )

    s5 = move(state, "up")

    print(f"S5\n\n{s5}")
    print("\n".join(state),"\n_________")
    print("\n".join(s5[0]))
    print(f"\nPossible Moves: {s5[1]}\n")
