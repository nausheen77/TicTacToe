board = [[".",".","."],[".",".","."],[".",".","."]]
WinPose = [["00","01","02"],["10","11","12"],["20","21","22"],["00","10","20"],["01","11","21"],["02","12","22"],["00","11","22"],["02","11","20"]]
check = False
def grid(board):
    for row in board:
        for item in row:
            print(item,end="  ")
        print()    

    
def moves():
    player = 'X'
    while True:
        if check == True:
            return
        grid(board)
        occupy(player)        
        print()
        if is_win(player) == True:
            print(f"{player} is Victorious")
            return
        elif is_draw() == True:
            print("Match is draw")
            return
        else:            
            if (player == 'X'):
                player = 'O'
            else:
                player = 'X'  

        
def occupy(player):
    global check 
    check = False
    move = input(f"{player} Turn: ")
    if move == 'Q':
        check = True
        return check
    try:
        row = int(move[0])
        col = int(move[1])
    except:
        print("You can only add numeric value (00 to 22)")
        occupy(player)
    if row<=2 and col<=2:

        if board[row][col] == '.':
            board[row][col] = player
        else:
            print("Position has already been occupied!!")
            occupy(player)        
    
    else:
        print("Your co-ordinate exceeds!!")
        occupy(player)

            
def is_win(player):
    for pose in WinPose:
        count = 0
        for item in pose:
            if board[int(item[0])][int(item[1])] == player:
                count = count + 1
        if (count == 3):
            return True
    return False                

def is_draw():
    count = 0
    for pose in board:
        if '.' not in pose:
            count = count + 1
    if count == 3:
        return True
    return False
   


while True:      
    print("Do you want to play?   y/n")

    choice = input()
    if choice == 'y':
        moves()
    elif choice == 'n':
        break
    


        