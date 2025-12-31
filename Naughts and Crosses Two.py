import random
def Initialise():
    global Rows
    global Columns
    Rows = 3
    Columns = 3
    Board = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']]
    return Board

def DisplayBoard(Board):
    print(' ----------- ')
    for x in range(Rows):
        Line = '|'
        for y in range(Columns):
            Line = Line + (' ' + Board[x][y] + ' |')
        print(Line)
        if x < Rows - 1:
            print('|---|---|---|')
        else:
            print(' ----------- ')

def AboutToWin(Board):
    Best = 0
    
    #Pos 1
    if ((Board[0][1] == Board[0][2] and Board[0][1] == '$') or (Board[1][0] == Board[2][0] and Board[1][0] == '$') or (Board[1][1] == Board[2][2] and Board[1][1] == '$'))and Board[0][0] == '1':
        Best = 1
    #Pos 2
    elif ((Board[0][2] == Board[0][0] and Board[0][2] == '$') or (Board[1][1] == Board[2][1] and Board[1][1] == '$'))and Board[0][1] == '2':
        Best = 2
    #Pos 3
    elif ((Board[0][1] == Board[0][0] and Board[0][1] == '$') or (Board[1][2] == Board[2][2] and Board[1][2] == '$') or (Board[1][1] == Board[2][0] and Board[1][1] == '$'))and Board[0][2] == '3':
        Best = 3
    #Pos 4
    elif ((Board[0][0] == Board[2][0] and Board[0][0] == '$') or (Board[1][1] == Board[1][2] and Board[1][1] == '$'))and Board[1][0] == '4':
        Best = 4
    #Pos 5
    elif ((Board[0][0] == Board[2][2] and Board[0][0] == '$') or (Board[0][2] == Board[2][0] and Board[0][2] == '$') or (Board[1][0] == Board[1][2] and Board[1][0] == '$') or (Board[0][1] == Board[2][1] and Board[0][1] == '$'))and Board[1][1] == '5':
        Best = 5
    #Pos 6
    elif ((Board[1][0] == Board[1][1] and Board[1][0] == '$') or (Board[0][2] == Board[2][2] and Board[0][2] == '$'))and Board[1][2] == '6':
        Best = 6
    #Pos 7
    elif ((Board[0][0] == Board[1][0] and Board[0][0] == '$') or (Board[2][1] == Board[2][2] and Board[2][1] == '$') or (Board[1][1] == Board[0][2] and Board[1][1] == '$'))and Board[2][0] == '7':
        Best = 7
    #Pos 8
    elif ((Board[0][1] == Board[1][1] and Board[0][1] == '$') or (Board[2][0] == Board[2][2] and Board[2][2] == '$'))and Board[2][1] == '8':
        Best = 8
    #Pos 9
    elif ((Board[0][0] == Board[1][1] and Board[1][1] == '$') or (Board[2][0] == Board[2][1] and Board[2][1] == '$') or (Board[0][2] == Board[1][2] and Board[0][2] == '$'))and Board[2][2] == '9':
        Best = 9

    #Pos 1
    elif ((Board[0][1] == Board[0][2] and Board[0][1] == 'X') or (Board[1][0] == Board[2][0] and Board[1][0] == 'X') or (Board[1][1] == Board[2][2] and Board[1][1] == 'X'))and Board[0][0] == '1':
        Best = 1
    #Pos 2
    elif ((Board[0][2] == Board[0][0] and Board[0][2] == 'X') or (Board[1][1] == Board[2][1] and Board[1][1] == 'X'))and Board[0][1] == '2':
        Best = 2
    #Pos 3
    elif ((Board[0][1] == Board[0][0] and Board[0][1] == 'X') or (Board[1][2] == Board[2][2] and Board[1][2] == 'X') or (Board[1][1] == Board[2][0] and Board[1][1] == 'X'))and Board[0][2] == '3':
        Best = 3
    #Pos 4
    elif ((Board[0][0] == Board[2][0] and Board[0][0] == 'X') or (Board[1][1] == Board[1][2] and Board[1][1] == 'X'))and Board[1][0] == '4':
        Best = 4
    #Pos 5
    elif ((Board[0][0] == Board[2][2] and Board[0][0] == 'X') or (Board[0][2] == Board[2][0] and Board[0][2] == 'X') or (Board[1][0] == Board[1][2] and Board[1][0] == 'X') or (Board[0][1] == Board[2][1] and Board[0][1] == 'X'))and Board[1][1] == '5':
        Best = 5
    #Pos 6
    elif ((Board[1][0] == Board[1][1] and Board[1][0] == 'X') or (Board[0][2] == Board[2][2] and Board[0][2] == 'X'))and Board[1][2] == '6':
        Best = 6
    #Pos 7
    elif ((Board[0][0] == Board[1][0] and Board[0][0] == 'X') or (Board[2][1] == Board[2][2] and Board[2][1] == 'X') or (Board[1][1] == Board[0][2] and Board[1][1] == 'X'))and Board[2][0] == '7':
        Best = 7
    #Pos 8
    elif ((Board[0][1] == Board[1][1] and Board[0][1] == 'X') or (Board[2][0] == Board[2][2] and Board[2][2] == 'X'))and Board[2][1] == '8':
        Best = 8
    #Pos 9
    elif ((Board[0][0] == Board[1][1] and Board[1][1] == 'X') or (Board[2][0] == Board[2][1] and Board[2][1] == 'X') or (Board[0][2] == Board[1][2] and Board[0][2] == 'X'))and Board[2][2] == '9':
        Best = 9

    #Middle
    if Best == 0:
        if (Board[1][1] == 'X'):
            if Board[0][0] == '1':
                Best = 1
            elif Board[0][2] == '3':
                Best = 3
            elif Board[2][0] == '7':
                Best = 7
            elif Board[2][2] == '9':
                Best = 9
    
        elif Board[1][1] == '5':
            Best = 5

        #Adjacent Corner Trick
        if Best == 0:
            if ((Board[0][0] == 'X' and (Board[0][2] == 'X' or Board[2][0] == 'X'))or(Board[2][2] == 'X' and (Board[0][2] == 'X' or Board[2][0] == 'X'))) and Board[1][1] == '5':
                Best = 5

            #Corner + Edge Trick
            elif ((Board[0][0] == 'X' and Board[2][1] == 'X') or (Board[1][0] == 'X' and Board[2][2] == 'X'))and Board[2][0] == '7':
                Best = 7

            elif ((Board[0][1] == 'X' and Board[2][2] == 'X') or (Board[0][0] == 'X' and Board[1][2] == 'X'))and Board[0][2] == '3':
                Best = 3

            elif ((Board[1][0] == 'X' and Board[0][2] == 'X') or (Board[2][0] == 'X' and Board[0][1] == 'X'))and Board[0][0] == '1':
                Best = 1

            elif ((Board[2][1] == 'X' and Board[0][2] == 'X') or (Board[2][0] == 'X' and Board[1][2] == 'X'))and Board[2][2] == '9':
                Best = 9

            #Two Adjacent Edges
            elif ((Board[0][1] == 'X' and Board[1][0] == 'X')and Board[0][0]=='1'):
                Best = 1

            elif ((Board[0][1] == 'X' and Board[1][2] == 'X')and Board[0][2]=='3'):
                Best = 3

            elif ((Board[1][0] == 'X' and Board[2][1] == 'X')and Board[2][0]=='7'):
                Best = 7
            
            elif ((Board[1][2] == 'X' and Board[2][1] == 'X')and Board[2][2]=='9'):
                Best = 9

            elif (Board[1][1] == '$' and ((Board[0][0] == 'X' and Board[2][2] == 'X')or(Board[0][2] == 'X' and Board[2][0]=='X')))and Board[1][0] == '4':
                Best = 4

            elif (Board[1][1] == '$' and ((Board[1][0] == 'X' and Board[1][2])or(Board[0][1] == 'X' and Board[2][1] == 'X')))and Board[1][0] == '1':
                Best = 1
            #2nd Best
            if Best == 0:
                Count = 1
                while Count <= 9:
                    Value = 0
                    if Count < 4:
                        if Board[0][Count - 1] != str(Count):
                            Value = Count
                            Count = 9
                    elif Count < 7:
                        Count = Count - 3
                        if Board[1][Count - 1] != str(Count):
                            Value = Count
                            Count = 9
                    else:
                        Count = Count - 6
                        if Board[2][Count - 1] != str(Count):
                            Value = Count
                            Count = 9
                    Count = Count + 1
                if Value != 0:
                    #Pos 1
                    if ((Board[0][1] == 'X' or Board[0][1] == '$')\
                       or (Board[0][2] == 'X' or Board[0][2] == '$')\
                       or (Board[1][0] == 'X' or Board[1][0] == '$')\
                       or (Board[2][0] == 'X' or Board[2][0] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[2][2] == 'X' or Board[2][2] == '$'))\
                       and (Board[0][0] != 'X' and Board[0][0] != '$'):
                        Best = 1
                    #Pos 2
                    elif ((Board[0][0] == 'X' or Board[0][0] == '$')\
                       or (Board[0][2] == 'X' or Board[0][2] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[2][1] == 'X' or Board[2][1] == '$'))\
                       and (Board[0][1] != 'X' and Board[0][1] != '$'):
                        Best = 2
                    #Pos 3
                    elif ((Board[0][1] == 'X' or Board[0][1] == '$')\
                       or (Board[0][0] == 'X' or Board[0][0] == '$')\
                       or (Board[1][2] == 'X' or Board[1][2] == '$')\
                       or (Board[2][2] == 'X' or Board[2][2] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[2][0] == 'X' or Board[2][0] == '$'))\
                       and (Board[0][2] != 'X' and Board[0][2] != '$'):
                        Best = 3
                    #Pos 4
                    elif ((Board[0][0] == 'X' or Board[0][0] == '$')\
                       or (Board[2][0] == 'X' or Board[2][0] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[1][2] == 'X' or Board[1][2] == '$'))\
                       and (Board[1][0] != 'X' and Board[1][0] != '$'):
                        Best = 4
                    #Pos 5
                    elif ((Board[0][1] == 'X' or Board[0][1] == '$')\
                       or (Board[0][0] == 'X' or Board[0][0] == '$')\
                       or (Board[0][2] == 'X' or Board[0][2] == '$')\
                       or (Board[1][2] == 'X' or Board[1][2] == '$')\
                       or (Board[2][2] == 'X' or Board[2][2] == '$')\
                       or (Board[1][0] == 'X' or Board[1][0] == '$')\
                       or (Board[2][1] == 'X' or Board[2][1] == '$')\
                       or (Board[2][0] == 'X' or Board[2][0] == '$'))\
                       and (Board[1][1] != 'X' and Board[1][1] != '$'):
                        Best = 5
                    #Pos 6
                    elif ((Board[0][2] == 'X' or Board[0][2] == '$')\
                       or (Board[2][2] == 'X' or Board[2][2] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[1][0] == 'X' or Board[1][0] == '$'))\
                       and (Board[1][2] != 'X' and Board[1][2] != '$'):
                        Best = 6
                    #Pos 7
                    elif ((Board[0][0] == 'X' or Board[0][0] == '$')\
                       or (Board[1][0] == 'X' or Board[1][0] == '$')\
                       or (Board[0][2] == 'X' or Board[0][2] == '$')\
                       or (Board[2][1] == 'X' or Board[2][1] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[2][2] == 'X' or Board[2][2] == '$'))\
                       and (Board[2][0] != 'X' and Board[2][0] != '$'):
                        Best = 7
                    #Pos 8
                    elif ((Board[2][0] == 'X' or Board[2][0] == '$')\
                       or (Board[2][2] == 'X' or Board[2][2] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[0][1] == 'X' or Board[0][1] == '$'))\
                       and (Board[2][1] != 'X' and Board[2][1] != '$'):
                        Best = 8
                    #Pos 9
                    elif ((Board[0][0] == 'X' or Board[0][0] == '$')\
                       or (Board[1][2] == 'X' or Board[1][2] == '$')\
                       or (Board[0][2] == 'X' or Board[0][2] == '$')\
                       or (Board[2][1] == 'X' or Board[2][1] == '$')\
                       or (Board[1][1] == 'X' or Board[1][1] == '$')\
                       or (Board[2][0] == 'X' or Board[2][0] == '$'))\
                       and (Board[2][2] != 'X' and Board[2][2] != '$'):
                        Best = 9
            
    return Best

def isWin(Board):
    Winner = False
    # Horizontals
    if Board[0][0] == Board[0][1] and Board[0][0] == Board[0][2]:
        Winner = Board[0][0]
    elif Board[1][0] == Board[1][1] and Board[1][0] == Board[1][2]:
        Winner = Board[1][0]
    elif Board[2][0] == Board[2][1] and Board[2][0] == Board[2][2]:
        Winner = Board[2][0]
    # Verticals
    elif Board[0][0] == Board[1][0] and Board[0][0] == Board[2][0]:
        Winner = Board[0][0]
    elif Board[0][1] == Board[1][1] and Board[0][1] == Board[2][1]:
        Winner = Board[0][1]
    elif Board[0][2] == Board[1][2] and Board[0][2] == Board[2][2]:
        Winner = Board[0][2]
    #Diagonals
    elif Board[0][0] == Board[1][1] and Board[0][0] == Board[2][2]:
        Winner = Board[0][0]
    elif Board[0][2] == Board[1][1] and Board[0][2] == Board[2][0]:
        Winner = Board[2][0]

    return Winner
    
def PlaceMove(Move, Coordinate, Board):
    Coordinate = int(Coordinate)
    if Coordinate < 4:
        Board[0][Coordinate - 1] = Move
    elif Coordinate < 7:
        Coordinate = Coordinate - 3
        Board[1][Coordinate - 1] = Move
    else:
        Coordinate = Coordinate - 6
        Board[2][Coordinate - 1] = Move

    return Board

def PlayerRound(Board, Round):

    if Round % 2 == 1:
        Move = 'X'
    else:
        Move = '$'

    DisplayBoard(Board)
    LoopStatus = True
    while LoopStatus == True:
        Option = input('Enter position or \'!\' to quit: ')
        if Option == '!':
            return 'Quit'
            LoopStatus = False
        elif (Option in Board[0] or Option in Board[1] or Option in Board[2]) and (Option != 'X' and Option != '$'):
            Board = PlaceMove(Move, Option, Board)
            return isWin(Board)
            LoopStatus = False
        else:
            print('Invalid position')

    return Board

def Player(Board):
    Round = 0
    End = False
    while End == False:
        Round = Round + 1
        End = PlayerRound(Board, Round)
        if Round == 9 and End == False:
            End = 'Draw'
    print('Final Board')
    DisplayBoard(Board)
    if End == 'Quit':
        print('Round ended prematurely - No winner')
    elif End == 'Draw':
        print('Draw - No winner')
    else:
        print('Winner -',End)

def BotRound(Board, Round, Option):
    if Option == '1':
        if Round % 2 == 1:
            Move = 'X'
            DisplayBoard(Board)
            LoopStatus = True
            while LoopStatus == True:
                Option = input('Enter position or \'!\' to quit: ')
                if Option == '!':
                    return 'Quit'
                    LoopStatus = False
                elif (Option in Board[0] or Option in Board[1] or Option in Board[2]) and (Option != 'X' and Option != '$'):
                    Board = PlaceMove(Move, Option, Board)
                    return isWin(Board)
                    LoopStatus = False
                else:
                    print('Invalid position')
        else:
            Move = '$'
            Valid = False
            while Valid == False:
                if AboutToWin(Board) == 0:
                    Option = str(random.randint(1, 9))
                else:
                    Option = str(AboutToWin(Board))
                if (Option in Board[0] or Option in Board[1] or Option in Board[2]) and (Option != 'X' and Option != '$'):
                    Board = PlaceMove(Move, Option, Board)
                    return isWin(Board)
                    Valid = True
    else:
        if Round % 2 == 0:
            Move = 'X'
            DisplayBoard(Board)
            LoopStatus = True
            while LoopStatus == True:
                Option = input('Enter position or \'!\' to quit: ')
                if Option == '!':
                    return 'Quit'
                    LoopStatus = False
                elif (Option in Board[0] or Option in Board[1] or Option in Board[2]) and (Option != 'X' and Option != '$'):
                    Board = PlaceMove(Move, Option, Board)
                    return isWin(Board)
                    LoopStatus = False
                else:
                    print('Invalid position')
        else:
            Move = '$'
            Valid = False
            while Valid == False:
                if AboutToWin(Board) == 0:
                    Option = str(random.randint(1, 9))
                else:
                    Option = str(AboutToWin(Board))
                if (Option in Board[0] or Option in Board[1] or Option in Board[2]) and (Option != 'X' and Option != '$'):
                    Board = PlaceMove(Move, Option, Board)
                    return isWin(Board)
                    Valid = True

    return Board

def Bot(Board):
    Correct = False
    while Correct == False:
        Option = input('First or second (1/2): ')
        if Option == '1' or Option == '2':
            Round = 0
            End = False
            while End == False:
                Round = Round + 1
                End = BotRound(Board, Round, Option)
                if Round == 9 and End == False:
                    End = 'Draw'
            print('Final Board')
            DisplayBoard(Board)
            if End == 'Quit':
                print('Round ended prematurely - No winner')
            elif End == 'Draw':
                print('Draw - No winner')
            elif End == 'X':
                print('You win')
            else:
                print('You lost')
            Correct = True
        else:
            print('Invalid Option')

def Main():
    UltimateLoop = False
    BigRound = 0
    while UltimateLoop == False:
        Board = Initialise()
        Opponent = input('Do you want to play a bot or player (! to quit): ')
        Opponent = Opponent.lower()
        if Opponent == 'player':
            BigRound = BigRound+1
            print('-- Round',BigRound,'--')
            Player(Board)
        elif Opponent == 'bot':
            BigRound = BigRound+1
            print('-- Round',BigRound,'--')
            Bot(Board)
        elif Opponent == '!':
            UltimateLoop = True
        else:
            print('Invalid option')
    
Main()
