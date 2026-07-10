import random
import copy


def generateRandomCell(grid:list) : # returns a random cell
    xCoordinates=[]
    yCoordinates=[]
    for i in range(len(grid)) :
        xCoordinates.append(i)
    for i in range(len(grid[0])) :
        yCoordinates.append(i)
    randomX=random.choice(xCoordinates)
    randomY=random.choice(yCoordinates)
    return randomX,randomY

def updateRandomCell(grid:list) : # puts either a 2 or a 4 in an empty random spot
    numberGenerateList=[2,2,2,2,2,2,2,2,2,4]
    flatGrid=[item for sublist in grid for item in sublist]
    if 0 in flatGrid :
        while True :
            randomCellX,randomCellY=generateRandomCell(grid)
            if grid[randomCellX][randomCellY]==0 :
                grid[randomCellX][randomCellY]=random.choice(numberGenerateList)
                break

def shiftGrid(grid:list,wasd:str) : # shifts all the elements in the grid to one side
    if wasd=='w':
        for cellY in range(len(grid[0])) :
            for i in range(len(grid)) :
                for cellX in range(len(grid)-1) :
                    if grid[cellX][cellY]==0 :
                        grid[cellX][cellY]=grid[cellX+1][cellY]
                        grid[cellX+1][cellY]=0
    elif wasd=='a' :
        for cellX in range(len(grid)) :
            for i in range(len(grid[0])) :
                for cellY in range(len(grid[0])-1) :
                    if grid[cellX][cellY]==0 :
                        grid[cellX][cellY]=grid[cellX][cellY+1]
                        grid[cellX][cellY+1]=0
    elif wasd=='s' :
        for cellY in range(len(grid[0])) :
            for i in range(len(grid)) :
                for cellX in range(1,len(grid)) :
                    if grid[-cellX][cellY]==0 :
                        grid[-cellX][cellY]=grid[-(cellX+1)][cellY]
                        grid[-(cellX+1)][cellY]=0
    elif wasd=='d' :
        for cellX in range(len(grid)) :
            for i in range(len(grid[0])) :
                for cellY in range(1,len(grid[0])) :
                    if grid[cellX][-cellY]==0 :
                        grid[cellX][-cellY]=grid[cellX][-(cellY+1)]
                        grid[cellX][-(cellY+1)]=0

def mergeGrid(grid:list,wasd:str,score:int) : # merges all the possible elements based on the direction and updates the score accordingly
    if wasd=='w' :
        for cellY in range(len(grid[0])) :
            for cellX in range(len(grid)-1) :
                if grid[cellX][cellY]==grid[cellX+1][cellY] and grid[cellX+1][cellY]!=0 :
                    grid[cellX][cellY]=grid[cellX][cellY]+grid[cellX+1][cellY]
                    score+=grid[cellX][cellY]
                    grid[cellX+1][cellY]=0
    elif wasd=='a' :
        for cellX in range(len(grid)) :
            for cellY in range(len(grid[0])-1) :
                if grid[cellX][cellY]==grid[cellX][cellY+1] and grid[cellX][cellY+1]!=0 :
                    grid[cellX][cellY]=grid[cellX][cellY]+grid[cellX][cellY+1]
                    score+=grid[cellX][cellY]
                    grid[cellX][cellY+1]=0
    elif wasd=='s' :
        for cellY in range(len(grid[0])) :
            for cellX in range(1,len(grid)) :
                if grid[-cellX][cellY]==grid[-(cellX+1)][cellY] and grid[-(cellX+1)][cellY]!=0 :
                    grid[-cellX][cellY]=grid[-cellX][cellY]+grid[-(cellX+1)][cellY]
                    score+=grid[-cellX][cellY]
                    grid[-(cellX+1)][cellY]=0
    elif wasd=='d' :
        for cellX in range(len(grid)) :
            for cellY in range(1,len(grid[0])) :
                if grid[cellX][-cellY]==grid[cellX][-(cellY+1)] and grid[cellX][-(cellY+1)]!=0 :
                    grid[cellX][-cellY]=grid[cellX][-cellY]+grid[cellX][-(cellY+1)]
                    score+=grid[cellX][-cellY]
                    grid[cellX][-(cellY+1)]=0
    return score

def check_winOrLose(grid:list,proceed:bool) : # checks if there is a win(that is 2048 is made) or loss (that is nothing changes the grid)
    tempGrid = copy.deepcopy(grid)
    wGrid = copy.deepcopy(grid)
    aGrid = copy.deepcopy(grid)
    sGrid = copy.deepcopy(grid)
    dGrid = copy.deepcopy(grid)
    tempScore=0
    flatGrid=[item for sublist in grid for item in sublist]
    shiftGrid(wGrid,'w')
    mergeGrid(wGrid,'w',tempScore)
    shiftGrid(wGrid,'w')
    shiftGrid(aGrid,'a')
    mergeGrid(aGrid,'a',tempScore)
    shiftGrid(aGrid,'a')
    shiftGrid(sGrid,'s')
    mergeGrid(sGrid,'s',tempScore)
    shiftGrid(sGrid,'s')
    shiftGrid(dGrid,'d')
    mergeGrid(dGrid,'d',tempScore)
    shiftGrid(dGrid,'d')
    if not proceed :
        if 2048 in flatGrid :
            return 'win'
        elif 0 not in flatGrid and tempGrid==wGrid and tempGrid==aGrid and tempGrid==sGrid and tempGrid==dGrid:
            return 'lose'
    else :
        if 0 not in flatGrid and tempGrid==wGrid and tempGrid==aGrid and tempGrid==sGrid and tempGrid==dGrid:
            return 'lose'

def updateGrid(grid:list,direction:str,score:int) : # updates the grid like in the actuall 2048 and generates a 2 or 4 in a random cell
    prevGrid=copy.deepcopy(grid)
    shiftGrid(grid,direction)
    score=mergeGrid(grid,direction,score)
    shiftGrid(grid,direction)
    if prevGrid!=grid :
        updateRandomCell(grid)
    return score

def updateHighScore(score:int,highScore:int) : # increases high score if score is greater than high score
    if score>=highScore :
        highScore=score
    return highScore

