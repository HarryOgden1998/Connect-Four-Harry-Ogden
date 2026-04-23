import sys

#-------------------------------------------------------------------------------------

def DisplayHelp():
    print("Please provide the following 3 integer arguments:")
    print("     1. Number of Rows")
    print("     2. Number of Columns")
    print("     3. Winning Token Target")
    print('e.g. "python', sys.argv[0], '5 5 4"')

#-------------------------------------------------------------------------------------

def DisplayGrid(Grid): 
    for Row in Grid:
        for x in Row:
            if x == 1:
                print("R  ", end="")
            elif x == 2:
                print("Y  ", end="")
            else:
                print("O  ", end="")
        print()

#-------------------------------------------------------------------------------------

def GetAdjacentValuesInDirection(Grid, Pos, Dir):
    if(len(Pos) != 2):
        print("warning: Position should be length of 2")
        return 0

    if(len(Dir) != 2):
        print("Warning: Direction should be length of 2")
        return 0

    Count = 0
    PrevPos = Pos
    while True:
        NextPos = (PrevPos[0] + Dir[0], PrevPos[1] + Dir[1])
        if not (0 <= NextPos[0] < NumRows) or not (0 <= NextPos[1] < NumCols):
            break

        PrevVal = Grid[PrevPos[0]][PrevPos[1]]
        NextVal = Grid[NextPos[0]][NextPos[1]]

        if PrevVal == NextVal:
            Count += 1
            PrevPos = NextPos
        else:
            break
    
    return Count

# Start Application-----------------------------------------------------------------

# Check for valid arguments
if len(sys.argv) != 4:
    print("Error: Incorrect number of arguments!")
    DisplayHelp()
    exit()

try:
    NumRows = int(sys.argv[1])
    NumCols = int(sys.argv[2])
    WinTarget = int(sys.argv[3])
except ValueError as e:
    print(e)
    DisplayHelp()
    exit()
except Exception:
    print("Something unexpected happened...")
    DisplayHelp()
    exit()

if NumRows <= 1 or NumCols <= 1 or WinTarget <= 1:
    print("Arguments must be greater than one!")
    exit()

if WinTarget > max(NumCols, NumRows):
    print("Winning Token Target to high for grid size")
    exit()

# Initialize game grid
Grid = [[0 for i in range(NumCols)] for j in range(NumRows)]
DisplayGrid(Grid)

# Begin game
PlayerOneTurn = True
HasWon = False
while not HasWon:
    
    # Receive input from current player
    while True:
        try:
            InputCol = int(input(f"P{"1" if PlayerOneTurn else "2"}, Which column would you like to place your token? "))
        except ValueError:
            print(f"Please provide an integer value within the range 1 - {NumCols}")
        else:
            if 1 <= InputCol <= NumCols: # Check column value is valid
                # Check space within column
                if Grid[0][InputCol - 1] != 0:
                    print("No space in selected column, please try again...")
                else:
                    break
            else:
                print(f"Please provide an integer value within the range 1 - {NumCols}")
    
    # Place token at specified column
    TokenPos = (0, 0)
    for x in reversed(range(NumRows)):
        if Grid[x][InputCol - 1] == 0:
            Grid[x][InputCol - 1] = 1 if PlayerOneTurn else 2
            TokenPos = (x, InputCol - 1)
            break

    DisplayGrid(Grid)

    # Check horizontal direction
    HorizontalCount = 1
    HorizontalCount += GetAdjacentValuesInDirection(Grid, TokenPos, (0, 1))  # Right
    HorizontalCount += GetAdjacentValuesInDirection(Grid, TokenPos, (0, -1)) # Left

    if HorizontalCount == WinTarget:
        print(f"Player {"One" if PlayerOneTurn else "Two"} has won! ")
        HasWon = True
        continue

    # Check vertical direction
    VerticalCount = 1
    VerticalCount += GetAdjacentValuesInDirection(Grid, TokenPos, (1, 0))   # Up
    VerticalCount += GetAdjacentValuesInDirection(Grid, TokenPos, (-1, 0))  # Down

    if VerticalCount == WinTarget:
        print(f"Player {"One" if PlayerOneTurn else "Two"} has won! ")
        HasWon = True
        continue

    # Check right diagonal direction
    RightDiagCount = 1
    RightDiagCount += GetAdjacentValuesInDirection(Grid, TokenPos, (1, 1))  # Up Right
    RightDiagCount += GetAdjacentValuesInDirection(Grid, TokenPos, (-1, -1))# Down Left

    if RightDiagCount == WinTarget:
        print(f"Player {"One" if PlayerOneTurn else "Two"} has won! ")
        HasWon = True
        continue

    # Check Left diagonal direction
    LeftDiagCount = 1
    LeftDiagCount += GetAdjacentValuesInDirection(Grid, TokenPos, (1, -1)) # Up Left
    LeftDiagCount += GetAdjacentValuesInDirection(Grid, TokenPos, (-1, 1)) # Down Right

    if LeftDiagCount == WinTarget:
        print(f"Player {"One" if PlayerOneTurn else "Two"} has won! ")
        HasWon = True
        continue

    # Switch player turns
    PlayerOneTurn = not PlayerOneTurn
