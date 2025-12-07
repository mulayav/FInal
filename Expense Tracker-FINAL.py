#input
budget = 400
#previous months over or under budget

thislist = ["June","August"]


#amountspent
food = []
games = []
gas = []
misc = []

#calculations
def thismonthcalc():
    thismonth= sum(food) + sum(games) + sum(gas) + sum(misc)
    thismonthcalc 
    overbudgetamount = 400 - thismonth
    if overbudgetamount < 0:
        overbudgetwarning()
        menu()
    else:
         print("you are " + str(overbudgetamount) + " under budget")
         menu()

def addmonth ():
    whatmonthwasbudgethit= input("what month was budget last hit ")
    global thislist
    thislist.append(whatmonthwasbudgethit)
    menu()




def overbudgetwarning(): 
     thismonth= sum(food) + sum(games) + sum(gas) + sum(misc)
     overbudgetamount =  thismonth - 400
     print("WARNING OVER BUDGET. Budget exceeded by:" + str(overbudgetamount))
     menu()
    
    
    
    

def thismonthfunc():
    thismonth= sum(food) + sum(games) + sum(gas) + sum(misc)
    lefttospend= 400- thismonth
    
    print("you have spent " + str(thismonth) + " this month")
    print("Food:" + str(food))
    print("games:" + str(games))
    print("gas:" + str(gas))
    print("misc:" + str(misc))

    menu()


#extra menu


def add():
    print("n/1.Food 2.games 3.gas 4.misc 5.Return to menu")
    choiceofexpense = input("Choice Of Expense: ")
    if choiceofexpense == '1':
        howmuchtoadd1= int(input("how much to add: "))
        global food
        food.append(howmuchtoadd1)
        
        add()
        
    elif choiceofexpense == '2':
        howmuchtoadd2 =int(input("how much to add: "))
        global games
        games.append(howmuchtoadd2)
        
        add()
        
    elif choiceofexpense == '3':
        howmuchtoadd3 = int(input("how much to add: "))
        global gas
        gas.append(howmuchtoadd3)
        
        add()
        
    elif choiceofexpense == '4':
        howmuchtoadd4 = int(input("how much to add: "))
        global misc
        misc.append(howmuchtoadd4)
        
        add()
        
    elif choiceofexpense == '5':
        
        menu()
    else:
        print ("invalid option")
        add()
#menu
def menu():
    print("1. Add expenses 2.Check if this month is in budget 3.Show amount spent this month 4. See Months budget was hit 5. Add month budget was hit 6. Exit program")
    menuchoice = input("Menu Choice: ")
    
    if menuchoice == '1':
        add()
    elif menuchoice == '2':
        thismonthcalc()
    elif  menuchoice == '3':
        thismonthfunc()
    elif menuchoice == '4':
        print(thislist)
        menu()
    elif menuchoice == '5':
        addmonth()
    elif menuchoice == '6':
        print("Thank you for Using!")
    else:
        print("invalid")
        menu()



menu()  
        






#output



