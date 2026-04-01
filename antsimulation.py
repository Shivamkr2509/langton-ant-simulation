import pygame
import random #mainly for implementing probability 

# Define constants
gridNumber = 40
cellSize = 15 #edge length of each cell
windowSize = gridNumber * cellSize #size of windows that will be visible
white = (255, 255, 255)            #colour
black = (0, 0, 0)                  #colour
lightRed = (255, 192, 192)          #colour
lightBlue = (192, 192, 255)          #colour
pheromoneA = "A"
pheromoneB = "B"
pheromoneDecayTime = 5 #pheromone will be visible for only last 5 blocks
fps = 10 #speed of movement

class LangtonsAnt:
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # N, E, S, W (up,right,down,left)

    def __init__(self, x, y, grid, pheromoneType, color):
        self.x = x
        self.y = y
        self.direction = 0  # Facing North initially
        self.grid = grid
        self.pheromoneType = pheromoneType
        self.color = color
        self.pheromonePosition = {}  # {(x, y): decayCount}

    def move(self):
        cellColor, pheromone = self.grid[self.y][self.x]   #this is declared list in class simulation line 81 
        decayCount = self.pheromonePosition.get((self.x, self.y), 0)
        pheromoneStrength = max(0, decayCount) / pheromoneDecayTime

        # Pheromone Influence Logic
        if pheromone == self.pheromoneType:
            if random.random() < max(0.8 * pheromoneStrength, 0.2):
                pass  # Move straight
            else:
                self.turn(90 if cellColor == white else -90) #change direction
        elif pheromone:
            if random.random() < max(0.2 * pheromoneStrength, 0.8):
                self.turn(90 if cellColor == white else -90)  #change direction
        else:
            self.turn(90 if cellColor == white else -90)  #change direction

        # Flip color
        newColor = black if cellColor == white else white
        self.grid[self.y][self.x] = [newColor, self.pheromoneType] #will change colour
        self.updatePheromonePosition(self.x, self.y) #will get updated for future use

        # Move forward
        dx, dy = self.directions[self.direction] #will choose value of dx and dy accordingly 
        self.x = (self.x + dx) % gridNumber #will move in x direction
        self.y = (self.y + dy) % gridNumber #will move in y direction

    def turn(self, angle):  
        turns = angle // 90 # as I have already given the value of directions so this will give that value for getting the direction
        self.direction = (self.direction + turns) % 4

    def updatePheromonePosition(self, x, y):
        self.pheromonePosition[(x, y)] = pheromoneDecayTime
        self.grid[y][x][1] = self.pheromoneType  # Replace existing pheromone
        # Decay pheromones
        for position in list(self.pheromonePosition.keys()):
            self.pheromonePosition[position] -= 1
            if self.pheromonePosition[position] <= 0:
                del self.pheromonePosition[position]
                px, py = position
                if 0 <= px < gridNumber and 0 <= py < gridNumber:
                    self.grid[py][px][1] = None

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x * cellSize, self.y * cellSize, cellSize, cellSize))

class Simulation:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((windowSize, windowSize))
        pygame.display.set_caption("Langton's Ant Simulation")
        self.clock = pygame.time.Clock()
        self.grid = [[[white, None] for _ in range(gridNumber)] for _ in range(gridNumber)]
        self.ant1 = LangtonsAnt(gridNumber // 3, gridNumber // 2, self.grid, pheromoneA, (255, 0, 0))  # Red ant
        self.ant2 = LangtonsAnt(2 * gridNumber // 3, gridNumber // 2, self.grid, pheromoneB, (0, 0, 255))  # Blue ant
        self.iterations = 0

    def drawGrid(self):
        for y in range(gridNumber):
            for x in range(gridNumber):
                color, pheromone = self.grid[y][x]
                if pheromone == pheromoneA:
                    color = lightRed
                elif pheromone == pheromoneB:
                    color = lightBlue
                pygame.draw.rect(self.screen, color, (x * cellSize, y * cellSize, cellSize, cellSize))
        for x in range(0, windowSize, cellSize):
            pygame.draw.line(self.screen, black, (x, 0), (x, windowSize))
        for y in range(0, windowSize, cellSize):
            pygame.draw.line(self.screen, black, (0, y), (windowSize, y))

    def displayIterationCount(self):
        font = pygame.font.SysFont(None, 24)
        text = font.render(f"Iterations: {self.iterations}", True, black)
        self.screen.blit(text, (10, 10))

    def run(self):
        running = True
        while running:
            self.screen.fill(white)
            self.drawGrid()
            self.ant1.move()
            self.ant2.move()
            self.ant1.draw(self.screen)
            self.ant2.draw(self.screen)
            self.displayIterationCount()
            self.iterations += 1
            pygame.display.flip()
            self.clock.tick(fps)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

        pygame.quit()

if __name__ == "__main__":
    Simulation().run()
