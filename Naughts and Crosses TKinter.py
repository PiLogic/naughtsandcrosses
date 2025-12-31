from tkinter import *
from tkinter import ttk
import random
import time

class NaughtsAndCrosses:

    def __init__(self): # Constructor

        self.root = Tk()
                          #Width #Height
        self.root.geometry('590x765')

        self.root.title('Naughts & Crosses')

        self.root.config(background = '#118888')

        self.PlayerToggle = True

        self.FirstToggle = True

        self.GameStart = False

        self.Round = 0

        self.CreateObjects()
    
        self.root.mainloop()

    def CreateObjects(self):

        self.Board=[['','',''],['','',''],['','','']]
        
        self.Board[0][0] = '1'
        self.Board[0][1] = '2'
        self.Board[0][2] = '3'
        self.Board[1][0] = '4'
        self.Board[1][1] = '5'
        self.Board[1][2] = '6'
        self.Board[2][0] = '7'
        self.Board[2][1] = '8'
        self.Board[2][2] = '9'
        
        Title = Label(self.root,
                       text = 'Naughts & Crosses',
                       bg = '#118888',
                       fg = 'White',
                       font = ('Quicksand', 42))
        Title.place(x = 50, y = 32)
        
        Base = Frame(self.root,
                       width = 490,
                       height = 465,
                     bg = 'White')
        Base.place(x=50, y = 150)


        Buttons = Frame(Base,
                       width = 390,
                       height = 365,
                       bg = 'White')
        Buttons.place(x=50, y = 50)
        
        self.Button1 = Button(Buttons,
                         text = self.Board[0][0],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('1'),
                         width = '4',
                         height = '2')
        self.Button1.place(x = 0, y = 0)

        self.Button2 = Button(Buttons,
                         text = self.Board[0][1],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('2'),
                         width = '4',
                         height = '2')
        self.Button2.place(x = 133, y = 0)

        self.Button3 = Button(Buttons,
                         text = self.Board[0][2],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('3'),
                         width = '4',
                         height = '2')
        self.Button3.place(x = 266, y = 0)

        self.Button4 = Button(Buttons,
                         text = self.Board[1][0],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('4'),
                         width = '4',
                         height = '2')
        self.Button4.place(x = 0, y = 125)

        self.Button5 = Button(Buttons,
                         text = self.Board[1][1],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('5'),
                         width = '4',
                         height = '2')
        self.Button5.place(x = 133, y = 125)

        self.Button6 = Button(Buttons,
                         text = self.Board[1][2],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('6'),
                         width = '4',
                         height = '2')
        self.Button6.place(x = 266, y = 125)

        self.Button7 = Button(Buttons,
                         text = self.Board[2][0],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('7'),
                         width = '4',
                         height = '2')
        self.Button7.place(x = 0, y = 250)

        self.Button8 = Button(Buttons,
                         text = self.Board[2][1],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('8'),
                         width = '4',
                         height = '2')
        self.Button8.place(x = 133, y = 250)

        self.Button9 = Button(Buttons,
                         text = self.Board[2][2],
                         font = ('Quicksand', 30),
                         fg = 'White',
                         bg = '#118888',
                         command = lambda : self.ButtonPress('9'),
                         width = '4',
                         height = '2')
        self.Button9.place(x = 266, y = 250)

        Bottom = Frame(self.root,
                       width = 490,
                       height = 75,
                     bg = 'White')
        Bottom.place(x=50, y = 655)

        PlayerOrBotText = Label(Bottom,
                       text = 'Opponent:',
                       fg = '#118888',
                       bg = 'White',
                       font = ('Quicksand', 15))
        PlayerOrBotText.place(x = 15, y = 23)

        self.PlayerOrBotButton = Button(Bottom,
                         text = 'Player',
                         font = ('Quicksand',15),
                         bg = 'White',
                         fg = '#118888',
                         command = self.PlayerOrBot,
                                        )
        self.PlayerOrBotButton.place(x = 125, y = 20)
        #self.PlayerOrBotButton.place_forget()
        self.FirstOrSecondText = Label(Bottom,
                       text = 'You move:',
                       fg = '#118888',
                       bg = 'White',
                       font = ('Quicksand', 15))
        #self.FirstOrSecondText.place(x = 220, y = 23)

        self.FirstOrSecondButton = Button(Bottom,
                         text = 'First',
                         font = ('Quicksand',15),
                         bg = 'White',
                         fg = '#118888',
                         command = self.FirstOrSecond)
        #self.FirstOrSecondButton.place(x = 325, y = 20)

        self.Play = Button(Bottom,
                         text = 'Play',
                         font = ('Quicksand',15),
                         bg = 'Green',
                         fg = 'White',
                         command = self.Play)
        self.Play.place(x = 400, y = 20)

    def ResetBoard(self):
        print(self.Board)
        self.Button1.config(text = self.Board[0][0])
        self.Button2.config(text = self.Board[0][1])
        self.Button3.config(text = self.Board[0][2])
        self.Button4.config(text = self.Board[1][0])
        self.Button5.config(text = self.Board[1][1])
        self.Button6.config(text = self.Board[1][2])
        self.Button7.config(text = self.Board[2][0])
        self.Button8.config(text = self.Board[2][1])
        self.Button9.config(text = self.Board[2][2])
        print('Reset')
                
    def PlayerOrBot(self):
        if self.GameStart == False:
            if self.PlayerToggle == True:
                self.PlayerToggle = False
                self.PlayerOrBotButton.config(text = 'Bot')
                self.FirstOrSecondText.place(x = 195, y = 23)
                self.FirstOrSecondButton.place(x = 300, y = 20)
            else:
                self.PlayerToggle = True
                self.PlayerOrBotButton.config(text = 'Player')
                self.FirstOrSecondText.place_forget()
                self.FirstOrSecondButton.place_forget()

    def FirstOrSecond(self):
        if self.GameStart == False:
            if self.FirstToggle == True:
                self.FirstToggle = False
                self.FirstOrSecondButton.config(text = 'Second')
            else:
                self.FirstToggle = True
                self.FirstOrSecondButton.config(text = 'First')


    def Play(self):
        if self.GameStart == False:
            self.GameStart = True
            if self.PlayerToggle == True:
                self.Move = 'X'
            else:
                if self.FirstToggle == False:
                    self.BotMove(1)
    
    def ButtonPress(self, value):
        if self.GameStart == True:
            if self.PlayerToggle == True:
                self.PlayerMove(value)
                if self.Move == 'X':
                    self.Move = 'O'
                else:
                    self.Move = 'X'
            else:
                self.BotMove(value)
                if self.FirstToggle == True:
                    if self.Round != 0:
                        self.BotMove(value)
                else:
                    self.BotMove(value)

    def PlayerMove(self, value):

        self.Round = self.Round + 1
        
        if value == '1' and self.Board[0][0] == '1':
            self.Board[0][0] = self.Move
        elif value == '2' and self.Board[0][1] == '2':
            self.Board[0][1] = self.Move
        elif value == '3' and self.Board[0][2] == '3':
            self.Board[0][2] = self.Move
        elif value == '4' and self.Board[1][0] == '4':
            self.Board[1][0] = self.Move
        elif value == '5' and self.Board[1][1] == '5':
            self.Board[1][1] = self.Move
        elif value == '6' and self.Board[1][2] == '6':
            self.Board[1][2] = self.Move
        elif value == '7' and self.Board[2][0] == '7':
            self.Board[2][0] = self.Move
        elif value == '8' and self.Board[2][1] == '8':
            self.Board[2][1] = self.Move
        elif value == '9' and self.Board[2][2] == '9':
            self.Board[2][2] = self.Move
        
        self.ResetBoard()
        Winner = self.IsWin()
        if Winner != False:
            self.End(Winner)
        elif self.Round == 9:
            self.End('Draw')           

    def BotMove(self, value):
        self.Round = self.Round + 1
        if self.FirstToggle:
            if self.Round % 2 == 1:
                self.Move = 'X'
                if value == '1' and self.Board[0][0] == '1':
                    self.Board[0][0] = self.Move
                elif value == '2' and self.Board[0][1] == '2':
                    self.Board[0][1] = self.Move
                elif value == '3' and self.Board[0][2] == '3':
                    self.Board[0][2] = self.Move
                elif value == '4' and self.Board[1][0] == '4':
                    self.Board[1][0] = self.Move
                elif value == '5' and self.Board[1][1] == '5':
                    self.Board[1][1] = self.Move
                elif value == '6' and self.Board[1][2] == '6':
                    self.Board[1][2] = self.Move
                elif value == '7' and self.Board[2][0] == '7':
                    self.Board[2][0] = self.Move
                elif value == '8' and self.Board[2][1] == '8':
                    self.Board[2][1] = self.Move
                elif value == '9' and self.Board[2][2] == '9':
                    self.Board[2][2] = self.Move
                self.ResetBoard()
            else:
                self.Move = 'O'
                Valid = False
                while Valid == False:
                    if self.AboutToWin() == 0:
                        Option = str(random.randint(1, 9))
                    else:
                        Option = str(self.AboutToWin())
                    print('Bot Move First')
                    print(Option)
                    print(self.Board)
                    if (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                        print('Bot Move Second')
                        value = Option
                        if value == '1' and self.Board[0][0] == '1':
                            self.Board[0][0] = self.Move
                        elif value == '2' and self.Board[0][1] == '2':
                            self.Board[0][1] = self.Move
                        elif value == '3' and self.Board[0][2] == '3':
                            self.Board[0][2] = self.Move
                        elif value == '4' and self.Board[1][0] == '4':
                            self.Board[1][0] = self.Move
                        elif value == '5' and self.Board[1][1] == '5':
                            self.Board[1][1] = self.Move
                        elif value == '6' and self.Board[1][2] == '6':
                            self.Board[1][2] = self.Move
                        elif value == '7' and self.Board[2][0] == '7':
                            self.Board[2][0] = self.Move
                        elif value == '8' and self.Board[2][1] == '8':
                            self.Board[2][1] = self.Move
                        elif value == '9' and self.Board[2][2] == '9':
                            self.Board[2][2] = self.Move
                        Valid = True
                        self.ResetBoard()
        else:
            if self.Round % 2 == 0:
                self.Move = 'X'
                if value == '1' and self.Board[0][0] == '1':
                    self.Board[0][0] = self.Move
                elif value == '2' and self.Board[0][1] == '2':
                    self.Board[0][1] = self.Move
                elif value == '3' and self.Board[0][2] == '3':
                    self.Board[0][2] = self.Move
                elif value == '4' and self.Board[1][0] == '4':
                    self.Board[1][0] = self.Move
                elif value == '5' and self.Board[1][1] == '5':
                    self.Board[1][1] = self.Move
                elif value == '6' and self.Board[1][2] == '6':
                    self.Board[1][2] = self.Move
                elif value == '7' and self.Board[2][0] == '7':
                    self.Board[2][0] = self.Move
                elif value == '8' and self.Board[2][1] == '8':
                    self.Board[2][1] = self.Move
                elif value == '9' and self.Board[2][2] == '9':
                    self.Board[2][2] = self.Move
                self.ResetBoard()
            else:
                self.Move = 'O'
                Valid = False
                while Valid == False:
                    if self.AboutToWin() == 0:
                        Option = str(random.randint(1, 9))
                    else:
                        Option = str(self.AboutToWin())
                    print('Bot Move First')
                    print(Option)
                    print(self.Board)
                    if (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                        print('Bot Move Second')
                        value = Option
                        if value == '1' and self.Board[0][0] == '1':
                            self.Board[0][0] = self.Move
                        elif value == '2' and self.Board[0][1] == '2':
                            self.Board[0][1] = self.Move
                        elif value == '3' and self.Board[0][2] == '3':
                            self.Board[0][2] = self.Move
                        elif value == '4' and self.Board[1][0] == '4':
                            self.Board[1][0] = self.Move
                        elif value == '5' and self.Board[1][1] == '5':
                            self.Board[1][1] = self.Move
                        elif value == '6' and self.Board[1][2] == '6':
                            self.Board[1][2] = self.Move
                        elif value == '7' and self.Board[2][0] == '7':
                            self.Board[2][0] = self.Move
                        elif value == '8' and self.Board[2][1] == '8':
                            self.Board[2][1] = self.Move
                        elif value == '9' and self.Board[2][2] == '9':
                            self.Board[2][2] = self.Move
                        Valid = True
                        self.ResetBoard()
                    
        Winner = self.IsWin()
        if Winner != False:
            self.End(Winner)
        elif self.Round == 9:
            self.End('Draw')
            

    def End(self, Winner):
        if Winner == 'Draw':
                print('No winner - Draw')
        elif self.PlayerToggle == True:
            print('Winner is',Winner)
        else:
            if Winner == 'X':
                print('You win')
            else:
                print('You lost')
        self.GameStart = False
        self.ResetBoard()
        self.Board[0][0] = '1'
        self.Board[0][1] = '2'
        self.Board[0][2] = '3'
        self.Board[1][0] = '4'
        self.Board[1][1] = '5'
        self.Board[1][2] = '6'
        self.Board[2][0] = '7'
        self.Board[2][1] = '8'
        self.Board[2][2] = '9'
        time.sleep(1)
        self.ResetBoard()
        self.Round = 0

    def AboutToWin(self):
        Best = 0
        
        #Pos 1
        if ((self.Board[0][1] == self.Board[0][2] and self.Board[0][1] == 'O') or (self.Board[1][0] == self.Board[2][0] and self.Board[1][0] == 'O') or (self.Board[1][1] == self.Board[2][2] and self.Board[1][1] == 'O'))and self.Board[0][0] == '1':
            Best = 1
        #Pos 2
        elif ((self.Board[0][2] == self.Board[0][0] and self.Board[0][2] == 'O') or (self.Board[1][1] == self.Board[2][1] and self.Board[1][1] == 'O'))and self.Board[0][1] == '2':
            Best = 2
        #Pos 3
        elif ((self.Board[0][1] == self.Board[0][0] and self.Board[0][1] == 'O') or (self.Board[1][2] == self.Board[2][2] and self.Board[1][2] == 'O') or (self.Board[1][1] == self.Board[2][0] and self.Board[1][1] == 'O'))and self.Board[0][2] == '3':
            Best = 3
        #Pos 4
        elif ((self.Board[0][0] == self.Board[2][0] and self.Board[0][0] == 'O') or (self.Board[1][1] == self.Board[1][2] and self.Board[1][1] == 'O'))and self.Board[1][0] == '4':
            Best = 4
        #Pos 5
        elif ((self.Board[0][0] == self.Board[2][2] and self.Board[0][0] == 'O') or (self.Board[0][2] == self.Board[2][0] and self.Board[0][2] == 'O') or (self.Board[1][0] == self.Board[1][2] and self.Board[1][0] == 'O') or (self.Board[0][1] == self.Board[2][1] and self.Board[0][1] == 'O'))and self.Board[1][1] == '5':
            Best = 5
        #Pos 6
        elif ((self.Board[1][0] == self.Board[1][1] and self.Board[1][0] == 'O') or (self.Board[0][2] == self.Board[2][2] and self.Board[0][2] == 'O'))and self.Board[1][2] == '6':
            Best = 6
        #Pos 7
        elif ((self.Board[0][0] == self.Board[1][0] and self.Board[0][0] == 'O') or (self.Board[2][1] == self.Board[2][2] and self.Board[2][1] == 'O') or (self.Board[1][1] == self.Board[0][2] and self.Board[1][1] == 'O'))and self.Board[2][0] == '7':
            Best = 7
        #Pos 8
        elif ((self.Board[0][1] == self.Board[1][1] and self.Board[0][1] == 'O') or (self.Board[2][0] == self.Board[2][2] and self.Board[2][2] == 'O'))and self.Board[2][1] == '8':
            Best = 8
        #Pos 9
        elif ((self.Board[0][0] == self.Board[1][1] and self.Board[1][1] == 'O') or (self.Board[2][0] == self.Board[2][1] and self.Board[2][1] == 'O') or (self.Board[0][2] == self.Board[1][2] and self.Board[0][2] == 'O'))and self.Board[2][2] == '9':
            Best = 9

        #Pos 1
        elif ((self.Board[0][1] == self.Board[0][2] and self.Board[0][1] == 'X') or (self.Board[1][0] == self.Board[2][0] and self.Board[1][0] == 'X') or (self.Board[1][1] == self.Board[2][2] and self.Board[1][1] == 'X'))and self.Board[0][0] == '1':
            Best = 1
        #Pos 2
        elif ((self.Board[0][2] == self.Board[0][0] and self.Board[0][2] == 'X') or (self.Board[1][1] == self.Board[2][1] and self.Board[1][1] == 'X'))and self.Board[0][1] == '2':
            Best = 2
        #Pos 3
        elif ((self.Board[0][1] == self.Board[0][0] and self.Board[0][1] == 'X') or (self.Board[1][2] == self.Board[2][2] and self.Board[1][2] == 'X') or (self.Board[1][1] == self.Board[2][0] and self.Board[1][1] == 'X'))and self.Board[0][2] == '3':
            Best = 3
        #Pos 4
        elif ((self.Board[0][0] == self.Board[2][0] and self.Board[0][0] == 'X') or (self.Board[1][1] == self.Board[1][2] and self.Board[1][1] == 'X'))and self.Board[1][0] == '4':
            Best = 4
        #Pos 5
        elif ((self.Board[0][0] == self.Board[2][2] and self.Board[0][0] == 'X') or (self.Board[0][2] == self.Board[2][0] and self.Board[0][2] == 'X') or (self.Board[1][0] == self.Board[1][2] and self.Board[1][0] == 'X') or (self.Board[0][1] == self.Board[2][1] and self.Board[0][1] == 'X'))and self.Board[1][1] == '5':
            Best = 5
        #Pos 6
        elif ((self.Board[1][0] == self.Board[1][1] and self.Board[1][0] == 'X') or (self.Board[0][2] == self.Board[2][2] and self.Board[0][2] == 'X'))and self.Board[1][2] == '6':
            Best = 6
        #Pos 7
        elif ((self.Board[0][0] == self.Board[1][0] and self.Board[0][0] == 'X') or (self.Board[2][1] == self.Board[2][2] and self.Board[2][1] == 'X') or (self.Board[1][1] == self.Board[0][2] and self.Board[1][1] == 'X'))and self.Board[2][0] == '7':
            Best = 7
        #Pos 8
        elif ((self.Board[0][1] == self.Board[1][1] and self.Board[0][1] == 'X') or (self.Board[2][0] == self.Board[2][2] and self.Board[2][2] == 'X'))and self.Board[2][1] == '8':
            Best = 8
        #Pos 9
        elif ((self.Board[0][0] == self.Board[1][1] and self.Board[1][1] == 'X') or (self.Board[2][0] == self.Board[2][1] and self.Board[2][1] == 'X') or (self.Board[0][2] == self.Board[1][2] and self.Board[0][2] == 'X'))and self.Board[2][2] == '9':
            Best = 9

        #Middle
        if Best == 0:
            if (self.Board[1][1] == 'X'):
                if self.Board[0][0] == '1':
                    Best = 1
                elif self.Board[0][2] == '3':
                    Best = 3
                elif self.Board[2][0] == '7':
                    Best = 7
                elif self.Board[2][2] == '9':
                    Best = 9
        
            elif self.Board[1][1] == '5':
                Best = 5

            #Adjacent Corner Trick
            if Best == 0:
                if ((self.Board[0][0] == 'X' and (self.Board[0][2] == 'X' or self.Board[2][0] == 'X'))or(self.Board[2][2] == 'X' and (self.Board[0][2] == 'X' or self.Board[2][0] == 'X'))) and self.Board[1][1] == '5':
                    Best = 5

                #Corner + Edge Trick
                elif ((self.Board[0][0] == 'X' and self.Board[2][1] == 'X') or (self.Board[1][0] == 'X' and self.Board[2][2] == 'X'))and self.Board[2][0] == '7':
                    Best = 7

                elif ((self.Board[0][1] == 'X' and self.Board[2][2] == 'X') or (self.Board[0][0] == 'X' and self.Board[1][2] == 'X'))and self.Board[0][2] == '3':
                    Best = 3

                elif ((self.Board[1][0] == 'X' and self.Board[0][2] == 'X') or (self.Board[2][0] == 'X' and self.Board[0][1] == 'X'))and self.Board[0][0] == '1':
                    Best = 1

                elif ((self.Board[2][1] == 'X' and self.Board[0][2] == 'X') or (self.Board[2][0] == 'X' and self.Board[1][2] == 'X'))and self.Board[2][2] == '9':
                    Best = 9

                #Two Adjacent Edges
                elif ((self.Board[0][1] == 'X' and self.Board[1][0] == 'X')and self.Board[0][0]=='1'):
                    Best = 1

                elif ((self.Board[0][1] == 'X' and self.Board[1][2] == 'X')and self.Board[0][2]=='3'):
                    Best = 3

                elif ((self.Board[1][0] == 'X' and self.Board[2][1] == 'X')and self.Board[2][0]=='7'):
                    Best = 7
                
                elif ((self.Board[1][2] == 'X' and self.Board[2][1] == 'X')and self.Board[2][2]=='9'):
                    Best = 9

                elif (self.Board[1][1] == 'O' and ((self.Board[0][0] == 'X' and self.Board[2][2] == 'X')or(self.Board[0][2] == 'X' and self.Board[2][0]=='X')))and self.Board[1][0] == '4':
                    Best = 4

                elif (self.Board[1][1] == 'O' and ((self.Board[1][0] == 'X' and self.Board[1][2])or(self.Board[0][1] == 'X' and self.Board[2][1] == 'X')))and self.Board[1][0] == '1':
                    Best = 1
                #2nd Best
                if Best == 0:
                    Count = 1
                    while Count <= 9:
                        Value = 0
                        if Count < 4:
                            if self.Board[0][Count - 1] != str(Count):
                                Value = Count
                                Count = 9
                        elif Count < 7:
                            Count = Count - 3
                            if self.Board[1][Count - 1] != str(Count):
                                Value = Count
                                Count = 9
                        else:
                            Count = Count - 6
                            if self.Board[2][Count - 1] != str(Count):
                                Value = Count
                                Count = 9
                        Count = Count + 1
                    if Value != 0:
                        #Pos 1
                        if ((self.Board[0][1] == 'X' or self.Board[0][1] == 'O')\
                           or (self.Board[0][2] == 'X' or self.Board[0][2] == 'O')\
                           or (self.Board[1][0] == 'X' or self.Board[1][0] == 'O')\
                           or (self.Board[2][0] == 'X' or self.Board[2][0] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[2][2] == 'X' or self.Board[2][2] == 'O'))\
                           and (self.Board[0][0] != 'X' and self.Board[0][0] != 'O'):
                            Best = 1
                        #Pos 2
                        elif ((self.Board[0][0] == 'X' or self.Board[0][0] == 'O')\
                           or (self.Board[0][2] == 'X' or self.Board[0][2] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[2][1] == 'X' or self.Board[2][1] == 'O'))\
                           and (self.Board[0][1] != 'X' and self.Board[0][1] != 'O'):
                            Best = 2
                        #Pos 3
                        elif ((self.Board[0][1] == 'X' or self.Board[0][1] == 'O')\
                           or (self.Board[0][0] == 'X' or self.Board[0][0] == 'O')\
                           or (self.Board[1][2] == 'X' or self.Board[1][2] == 'O')\
                           or (self.Board[2][2] == 'X' or self.Board[2][2] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[2][0] == 'X' or self.Board[2][0] == 'O'))\
                           and (self.Board[0][2] != 'X' and self.Board[0][2] != 'O'):
                            Best = 3
                        #Pos 4
                        elif ((self.Board[0][0] == 'X' or self.Board[0][0] == 'O')\
                           or (self.Board[2][0] == 'X' or self.Board[2][0] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[1][2] == 'X' or self.Board[1][2] == 'O'))\
                           and (self.Board[1][0] != 'X' and self.Board[1][0] != 'O'):
                            Best = 4
                        #Pos 5
                        elif ((self.Board[0][1] == 'X' or self.Board[0][1] == 'O')\
                           or (self.Board[0][0] == 'X' or self.Board[0][0] == 'O')\
                           or (self.Board[0][2] == 'X' or self.Board[0][2] == 'O')\
                           or (self.Board[1][2] == 'X' or self.Board[1][2] == 'O')\
                           or (self.Board[2][2] == 'X' or self.Board[2][2] == 'O')\
                           or (self.Board[1][0] == 'X' or self.Board[1][0] == 'O')\
                           or (self.Board[2][1] == 'X' or self.Board[2][1] == 'O')\
                           or (self.Board[2][0] == 'X' or self.Board[2][0] == 'O'))\
                           and (self.Board[1][1] != 'X' and self.Board[1][1] != 'O'):
                            Best = 5
                        #Pos 6
                        elif ((self.Board[0][2] == 'X' or self.Board[0][2] == 'O')\
                           or (self.Board[2][2] == 'X' or self.Board[2][2] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[1][0] == 'X' or self.Board[1][0] == 'O'))\
                           and (self.Board[1][2] != 'X' and self.Board[1][2] != 'O'):
                            Best = 6
                        #Pos 7
                        elif ((self.Board[0][0] == 'X' or self.Board[0][0] == 'O')\
                           or (self.Board[1][0] == 'X' or self.Board[1][0] == 'O')\
                           or (self.Board[0][2] == 'X' or self.Board[0][2] == 'O')\
                           or (self.Board[2][1] == 'X' or self.Board[2][1] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[2][2] == 'X' or self.Board[2][2] == 'O'))\
                           and (self.Board[2][0] != 'X' and self.Board[2][0] != 'O'):
                            Best = 7
                        #Pos 8
                        elif ((self.Board[2][0] == 'X' or self.Board[2][0] == 'O')\
                           or (self.Board[2][2] == 'X' or self.Board[2][2] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[0][1] == 'X' or self.Board[0][1] == 'O'))\
                           and (self.Board[2][1] != 'X' and self.Board[2][1] != 'O'):
                            Best = 8
                        #Pos 9
                        elif ((self.Board[0][0] == 'X' or self.Board[0][0] == 'O')\
                           or (self.Board[1][2] == 'X' or self.Board[1][2] == 'O')\
                           or (self.Board[0][2] == 'X' or self.Board[0][2] == 'O')\
                           or (self.Board[2][1] == 'X' or self.Board[2][1] == 'O')\
                           or (self.Board[1][1] == 'X' or self.Board[1][1] == 'O')\
                           or (self.Board[2][0] == 'X' or self.Board[2][0] == 'O'))\
                           and (self.Board[2][2] != 'X' and self.Board[2][2] != 'O'):
                            Best = 9
                
        return Best

    def IsWin(self):
        Winner = False
        # Horizontals
        if self.Board[0][0] == self.Board[0][1] and self.Board[0][0] == self.Board[0][2]:
            Winner = self.Board[0][0]
        elif self.Board[1][0] == self.Board[1][1] and self.Board[1][0] == self.Board[1][2]:
            Winner = self.Board[1][0]
        elif self.Board[2][0] == self.Board[2][1] and self.Board[2][0] == self.Board[2][2]:
            Winner = self.Board[2][0]
        # Verticals
        elif self.Board[0][0] == self.Board[1][0] and self.Board[0][0] == self.Board[2][0]:
            Winner = self.Board[0][0]
        elif self.Board[0][1] == self.Board[1][1] and self.Board[0][1] == self.Board[2][1]:
            Winner = self.Board[0][1]
        elif self.Board[0][2] == self.Board[1][2] and self.Board[0][2] == self.Board[2][2]:
            Winner = self.Board[0][2]
        #Diagonals
        elif self.Board[0][0] == self.Board[1][1] and self.Board[0][0] == self.Board[2][2]:
            Winner = self.Board[0][0]
        elif self.Board[0][2] == self.Board[1][1] and self.Board[0][2] == self.Board[2][0]:
            Winner = self.Board[2][0]

        return Winner

    def PlayerRound(Board, Round):

        if Round % 2 == 1:
            Move = 'X'
        else:
            Move = 'O'

        DisplayBoard(Board)
        LoopStatus = True
        while LoopStatus == True:
            Option = input('Enter position or \'!\' to quit: ')
            if Option == '!':
                return 'Quit'
                LoopStatus = False
            elif (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                Board = self.PlaceMove(Move, Option, Board)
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
                    elif (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                        Board = self.PlaceMove(Move, Option, Board)
                        return isWin(Board)
                        LoopStatus = False
                    else:
                        print('Invalid position')
            else:
                Move = 'O'
                Valid = False
                while Valid == False:
                    if AboutToWin(Board) == 0:
                        Option = str(random.randint(1, 9))
                    else:
                        Option = str(AboutToWin(Board))
                    if (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                        Board = self.PlaceMove(Move, Option, Board)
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
                    elif (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                        Board = self.PlaceMove(Move, Option, Board)
                        return isWin(Board)
                        LoopStatus = False
                    else:
                        print('Invalid position')
            else:
                Move = 'O'
                Valid = False
                while Valid == False:
                    if AboutToWin(Board) == 0:
                        Option = str(random.randint(1, 9))
                    else:
                        Option = str(AboutToWin(Board))
                    if (Option in self.Board[0] or Option in self.Board[1] or Option in self.Board[2]) and (Option != 'X' and Option != 'O'):
                        Board = self.PlaceMove(Move, Option, Board)
                        return isWin(Board)
                        Valid = True

        return Board
        
m = NaughtsAndCrosses()
