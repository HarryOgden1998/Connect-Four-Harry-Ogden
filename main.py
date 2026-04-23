import sys

def DisplayHelp():
    print("Please provide the following 3 integer arguments:")
    print("     1. Number of Rows")
    print("     2. Number of Columns")
    print("     3. Winning Token Target")
    print('e.g. "python', sys.argv[0], '5 5 4"')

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
Grid = [[0]*NumCols]*NumRows
PlayerOneTurn = True

IsRunning = True
while IsRunning:
    
    # Receive input from current player
    while True:
        try:
            InputCol = int(input(f"P{"1" if PlayerOneTurn else "2"}, Which column would you like to place your token?"))
        except ValueError:
            print(f"Please provide an integer value within the range 1 - {NumCols}")
        else:
            if 1 <= InputCol <= NumCols:
                break
            else:
                print(f"Please provide an integer value within the range 1 - {NumCols}")

    # Displat current game grid
    for Row in Grid:
        print(Row) 

    # Switch player turns
    PlayerOneTurn = not PlayerOneTurn
    
    IsRunning = False
