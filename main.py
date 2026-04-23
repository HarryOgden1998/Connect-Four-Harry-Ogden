import sys

def DisplayHelp():
    print("Please provide the following 3 integer arguments:")
    print("     1. Number of Rows")
    print("     2. Number of Columns")
    print("     3. Winning Token Target")
    print('e.g. "python', sys.argv[0], '5 5 4"')

def GetAdjacentValuesInDirection(Grid, StartPos, Dir):
    AdjCount = 0
    PrevPos = StartPos
    while True:
        NextPos = (PrevPos[0] + Dir[0], PrevPos[1] + Dir[1])
        if not (0 <= NextPos[0] < NumRows) or not (0 <= NextPos[0] < NumCols):
            break

        PrevVal = Grid[PrevPos[0]][PrevPos[1]]
        NextVal = Grid[NextPos[0]][NextPos[1]]

        if PrevVal == NextVal:
            AdjCount += 1
            PrevPos = NextPos
        else:
            break
    
    return AdjCount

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

if NumRows <= 0 or NumCols <= 0 or WinTarget <= 0:
    print("Arguments must be greater than zero!")
    exit()

# Initialize game grid
Grid = [[0 for i in range(NumCols)] for j in range(NumRows)]
for Row in Grid:
    print(Row)

PlayerOneTurn = True
IsRunning = True
while IsRunning:
    
    # Receive input from current player
    while True:
        try:
            InputCol = int(input(f"P{"1" if PlayerOneTurn else "2"}, Which column would you like to place your token? "))
        except ValueError:
            print(f"Please provide an integer value within the range 1 - {NumCols}")
        else:
            if 1 <= InputCol <= NumCols:
                break
            else:
                print(f"Please provide an integer value within the range 1 - {NumCols}")
    
    # Place token at specified column
    PlacedPos = (0, 0)
    for x in reversed(range(NumRows)):
        if Grid[x][InputCol - 1] == 0:
            Grid[x][InputCol - 1] = 1 if PlayerOneTurn else 2
            PlacedPos = (x, InputCol - 1)
            break

    # Display current game grid
    for Row in Grid:
        print(Row) 

    # Check horizontal direction
    HorizontalCount = 1
    HorizontalCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (0, 1))
    HorizontalCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (0, -1))

    if HorizontalCount == WinTarget:
        print(f"Player{"One" if PlayerOneTurn else "Two"}, has won! ")
        exit()

    # Check vertical direction
    VerticalCount = 1
    VerticalCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (1, 0))
    VerticalCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (-1, 0))

    if VerticalCount == WinTarget:
        print(f"Player{"One" if PlayerOneTurn else "Two"}, has won! ")
        exit()

    # Check right diagonal direction
    RightDiagCount = 1
    RightDiagCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (1, 1))
    RightDiagCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (-1, -1))

    if RightDiagCount == WinTarget:
        print(f"Player{"One" if PlayerOneTurn else "Two"}, has won! ")
        exit()

    # Check Left diagonal direction
    LeftDiagCount = 1
    LeftDiagCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (1, -1))
    LeftDiagCount += GetAdjacentValuesInDirection(Grid, PlacedPos, (-1, 1))

    if LeftDiagCount == WinTarget:
        print(f"Player{"One" if PlayerOneTurn else "Two"}, has won! ")
        exit()

    # Switch player turns
    PlayerOneTurn = not PlayerOneTurn
