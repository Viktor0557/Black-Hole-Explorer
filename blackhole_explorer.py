from math import sqrt
import time
import pygame
import time
start = time.perf_counter()

def strength(g, source, dist):
  x = g * source / dist**2
  return x

class Vector:
  def __init__(self, x, y):
    self.x = x
    self.y = y
  def length(self):
    return sqrt(self.x**2 + self.y**2)
  def normalize(self):
    length = self.length()
    x = (self.x / length)
    y = (self.y / length)
    newVector = Vector(x, y)
    return newVector
  def subtract(self, other):
    x = self.x - other.x
    y = self.y - other.y
    subtracted = Vector(x, y)
    return subtracted
  def multiply(self, number):
    x = self.x * number
    y = self.y * number
    multiplied = Vector(x, y)
    return multiplied
  def add(self, other):
    x = self.x + other.x
    y = self.y + other.y
    addedVec = Vector(x, y)
    return addedVec
  def divide(self, number):
    return Vector(self.x / number, self.y / number)
  def multiplyVectors(self, number):
      x = self.x * number.x
      y = self.y * number.y
      multiplied = Vector(x, y)
      return multiplied
  
class Physics:
  def gravityAcc(self, source: Vector, target: Vector, mass):
    if source.x != target.x or source.y != target.y:
      direction = source.subtract(target) # Kiszámolom a távolságot, marad Vektor
      dist = direction.length() # Kiszámolom a hosszúságot ez csak a hosszát menti ez egy float-á alakul
      G = 1 # NEM VALÓS, FEJLESZTÉS UTÁN MEG KELL VÁLTOZTATNI EREDETI GRAVITÁCIÓRA
      strng = strength(G, mass, dist)
      direction = direction.normalize() # Normalizálom
      calculateGravityAcc = direction.multiply(strng)
      checkResult = sqrt(direction.x**2 + direction.y**2)
      if abs(checkResult - 1) > 0.001 :
        raise Exception("NORMALIZÁLT ELLENŐRZÉS MEGBUKOTT! A SZÁM NAGYOBB VAGY KISEBB", checkResult)
      return calculateGravityAcc
    else:
      return Vector(x=0, y=0)
    
  def gravityForce(self, source, target):
    if source.position.x != target.position.x or source.position.y != target.position.y:
      G = 1
      direction = source.position.subtract(target.position)
      dist = direction.length()
      forceStrength = G * source.mass * target.mass / dist**2
      force = direction.normalize().multiply(forceStrength)
      return force
    else:
      return Vector(0, 0)
    
  def calculateOrbit(self, mainBody, planetBody):
    if planetBody.position.x != mainBody.position.x or planetBody.position.y != mainBody.position.y:
      clockwise = True
      direction = mainBody.position.subtract(planetBody.position)
      directionLen = direction.length() # r távolság
      normDirection = direction.normalize() # irány
      if clockwise:
        orbitDirection = Vector(-normDirection.y, normDirection.x)
      else:
        orbitDirection = Vector(normDirection.y, -normDirection.x)
        
      orbitSpeed = sqrt(1 * mainBody.mass / directionLen)
      planetBody.velocity = orbitDirection.multiply(orbitSpeed)
      return planetBody.velocity
    else:
      return Vector(0, 0)
        
class Body:
  def __init__(self, position: Vector, velocity: Vector, acceleration: Vector, force: Vector, name, mass, radius):
    self.name = name
    self.position = position
    self.velocity = velocity
    self.acceleration = acceleration
    self.force = force
    self.mass = mass
    self.radius = radius

  def update(self, deltaTime):
    # gravitáció → acceleration → velocity → position!!!!

    multiplyTime = self.acceleration.multiply(deltaTime)
    # Megszorzom a velocity-t az eltelt idővel ami az összeadáshoz kell
    # Megkapom mennyit változott a megadott frame alatt a velocity
    addVelTime = self.velocity.add(multiplyTime)
    # Összeadom az új velocity-be a régi velocityt változását
    # így megkapom a jelenlegi frame sebességét
    self.velocity = addVelTime
    # elmentem hogy a pozíció már az új velocity-t használja mert ebből fog indulni

    self.position = self.position.add(
      self.velocity.multiply(deltaTime)
    )
    # Ez azt számolta ki hogy a külső behatások alapján jelenleg milyen lett a pozíciója és sebessége
    return self.position

class Engine:
  def __init__(self):
    sun = Body(
    name="Sun",
    position=Vector(0, 0),
    velocity=Vector(0, 0),
    acceleration=Vector(0, 0),
    mass=100000,
    radius=30,
    force=Vector(0, 0)
    )

    mercury = Body(
        name="Mercury",
        position=Vector(80, 0),
        velocity=Vector(0, 35),
        acceleration=Vector(0, 0),
        mass=1,
        radius=4,
        force=Vector(0, 0)
    )

    venus = Body(
        name="Venus",
        position=Vector(130, 0),
        velocity=Vector(0, 27),
        acceleration=Vector(0, 0),
        mass=2,
        radius=5,
        force=Vector(0, 0)
    )

    earth = Body(
        name="Earth",
        position=Vector(180, 0),
        velocity=Vector(0, 23.57),
        acceleration=Vector(0, 0),
        mass=3,
        radius=6,
        force=Vector(0, 0)
    )

    mars = Body(
        name="Mars",
        position=Vector(230, 0),
        velocity=Vector(0, 20.84),
        acceleration=Vector(0, 0),
        mass=2,
        radius=5,
        force=Vector(0, 0)
    )

    jupiter = Body(
    name="Jupiter",
    position=Vector(400, 0),
    velocity=Vector(10, 0),
    acceleration=Vector(0, 0),
    mass=1,
    radius=12,
    force=Vector(0, 0)
    )

    saturn = Body(
        name="Saturn",
        position=Vector(550, 0),
        velocity=Vector(0, 0),
        acceleration=Vector(0, 0),
        mass=1,
        radius=10,
        force=Vector(0, 0)
    )

    self.bodies = [
      # earth,
      # sun,
      # mercury,
      # venus,
      # mars,
      jupiter,
      saturn,
    ]
    self.physics = Physics()
    # for i in self.bodies:
    #   if i is sun:
    #     continue
    #   i.velocity = self.physics.calculateOrbit(sun, i) #!! feketelyuk közti gravitálás, vissza kapcsolni teszt után
  def calcAllPlanet(self):
    steps = 0
    for s in self.bodies:  # test gyorsulás számítása
      for t in self.bodies[steps:]: # melyik testre számoljuk a gravitációt
        if t is s:
          continue
        else:
          force = self.physics.gravityForce(s, t)
          t.force = t.force.add(force)
          s.force = s.force.subtract(force)
      steps += 1

  def update(self, deltaTime):
    for pos in self.bodies:
      pos.force = Vector(0, 0)
    self.calcAllPlanet()
    for pos in self.bodies:
      pos.acceleration = pos.force.divide(pos.mass)
    collisionTime, s, t = self.detectCollision(deltaTime)
    if collisionTime is None: # Ha nincs ütközés
      for pos in self.bodies:
        pos.update(deltaTime)
    else:
      remainingTime = deltaTime - collisionTime
      distance = t.position.subtract(s.position)
      direction = distance.normalize() # t=0.1,0
      print(direction)
      for pos in self.bodies:
        pos.update(collisionTime)

      relativeVelocity = t.velocity.subtract(s.velocity)
                
      # A relatív sebességből az ütközés irányába eső rész
      relativeSpeedAlongNormal = (relativeVelocity.x * direction.x + 
                                relativeVelocity.y * direction.y)
      
      j = (-(1 + 1) * relativeSpeedAlongNormal) / (1/s.mass + 1/t.mass) # Ütközés lökésének nagysága
      impulse = direction.multiply(j)
      velocityChangeT = impulse.divide(t.mass)
      velocityChangeS = impulse.divide(s.mass)
      svelocity = s.velocity.subtract(velocityChangeS)
      tvelocity = t.velocity.add(velocityChangeT)
      t.velocity = tvelocity
      s.velocity = svelocity
      
      for pos in self.bodies:
        pos.update(remainingTime)
      
  def detectCollision(self, deltaTime):
    steps = 0
    for s in self.bodies:  # test gyorsulás számítása
      for t in self.bodies[steps:]: # melyik testre számoljuk a gravitációt
        if t is s:
          continue
        else:
          collisionTime = None
          distance = t.position.subtract(s.position)
          
          # A két test egymáshoz viszonyított sebessége
          relativeVelocity = t.velocity.subtract(s.velocity)
          
          a = relativeVelocity.x**2 + relativeVelocity.y**2
          b = 2 * (
              distance.x * relativeVelocity.x +
              distance.y * relativeVelocity.y
          )
          c = (
              distance.x**2 +
              distance.y**2 -
              (s.radius + t.radius)**2
          )
          
          # Megnézzük, van-e olyan időpont, amikor a két test pontosan összeér.
          discriminant = b**2 - 4 * a * c 
          if discriminant >= 0:
            t1 = (-b - sqrt(discriminant)) / (2 * a)
            t2 = (-b + sqrt(discriminant)) / (2 * a)

            # print("t1:", t1)
            # print("t2:", t2)
            validTimes = [] # ide gyűjtjük azt a t-t amelyik megfelel
            if 0 <= t1 <= deltaTime: 
              # nem lehet negatív mert akkor már megtörtént az ütközés
              validTimes.append(t1)

            if 0 <= t2 <= deltaTime:
              validTimes.append(t2)

            if validTimes:
              collisionTime = min(validTimes)
            
              return collisionTime, s, t
      steps += 1
      
    return None, None, None
            
  
  def calculateMonumentEnergy(self):
    # 1. Kiszámolom az impulzust:
    # sourceP = s.velocity.multiply(s.mass)
    # targetP = t.velocity.multiply(t.mass)
    # # 2. Impulzus megmaradás, p₁ + p₂ = p₁' + p₂'
    # totalPulse = sourceP.add(targetP)  
    # # 3. Mozgási energia
    # sourceSquareVel = s.velocity.x**2 + s.velocity.y**2 # -100
    # targetSquareVel = t.velocity.x**2 + t.velocity.y**2 # 100
    # sourceE = 1/2 * s.mass * sourceSquareVel # elvárt kimenet - 500
    # targetE = 1/2 * t.mass * targetSquareVel # elvárt kimenet 5000
    # # 4. Rugalmas ütközésnél:
    # totalEnergy = sourceE + targetE # elvárt kimenet 4500 
    pass
  
class Camera:
  def __init__(self):
    self.position = Vector(0, 0)
    
  def convertPos(self, position):
    worldCord = position.subtract(self.position)
    center = Vector(1920/2, 1080/2)
    moveCamera = center.add(worldCord)
    return moveCamera
    
class Render:
  # Initialize Pygame
  def make_window(self):
    pygame.init()
    # Set up the game window
    screen = pygame.display.set_mode((1920, 1080))
    pygame.display.set_caption("Hello Pygame")
    running = True
    engine = Engine()
    bg = (1, 1, 1)
    camera = Camera()
    
    clock = pygame.time.Clock()
    
    self.physics = Physics()
    
    font = pygame.font.SysFont(None, 18)  # Alapértelmezett betűtípus, 36 px
    
    debug = False
    simTime = 0
    accumulate = 0
    deltaTime = 0.001
    
    while running:
      elapsed = clock.tick(60) / 1000
      movement = Vector(0, 0)
      keys = pygame.key.get_pressed()
      if keys[pygame.K_w]:
        movement = movement.add(Vector(0, -10))
      if keys[pygame.K_s]:
        movement = movement.add(Vector(0, 10))
      if keys[pygame.K_d]:
        movement = movement.add(Vector(10, 0))
      if keys[pygame.K_a]:
        movement = movement.add(Vector(-10, 0))
      if keys[pygame.K_h]:
        debug = True
      else:
        debug = False
      if keys[pygame.K_SPACE]:
        engine.update(1)
        
      camera.position = camera.position.add(movement)
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          running = False
      accumulate += elapsed
      
      while accumulate >= deltaTime:
        # print("Elég Idő")
        engine.update(deltaTime)
        accumulate -= deltaTime
        # print("acc", accumulate)
        # print("deltaTime", deltaTime)
        # print("clock", elapsed)
        simTime += deltaTime
        screen.fill(bg)
      for i in engine.bodies:
        moveCam = camera.convertPos(i.position)
        normAcc = i.acceleration.normalize()  
        if debug:
          # texts
          # GRAV
          textGrav = font.render("Eredő gravitációs gyorsulás iránya", True, (255, 140, 0))
          
          # NAME
          textPlanetName = font.render(f"Name: {i.name}", True, (255, 80, 80))
          
          # POS
          textPos = font.render(f"POZ X: {i.position.x:.2f},  POZ Y: {i.position.y:.2f}", True, (0, 100, 255))
          
          # VELOCITY
          textVel = font.render(f"VEL X: {i.velocity.x:.2f}, VEL Y: {i.velocity.y:.2f}", True, (0, 150, 0))
          
          # ACC
          textAcc = font.render(f"ACC X: {i.acceleration.x:.4f} ACC Y: {i.acceleration.y:.4f}", True, (150, 0, 200))
          
          # show texts
          # Name
          screen.blit(textPlanetName, (moveCam.x - 10, moveCam.y + i.radius + 5))
          
          # POS
          screen.blit(textPos, (moveCam.x - 10, moveCam.y + i.radius + 15))
          
          # VELOCITY
          screen.blit(textVel, (moveCam.x - 10, moveCam.y + i.radius + 25))
          
          # ACC
          screen.blit(textAcc, (moveCam.x - 10, moveCam.y + i.radius + 35))
          
          # GRAV
          screen.blit(textGrav, (
            (moveCam.x + i.radius, moveCam.y),
            ))
          pygame.draw.line(screen, (255, 140, 0), 
                           (moveCam.x, moveCam.y), 
                           (moveCam.x + ((i.radius * normAcc.x) * 2), moveCam.y + ((i.radius * normAcc.y) * 2))
                           , 3)
        
        pygame.draw.circle(screen, (159, 193, 100), [moveCam.x, moveCam.y], i.radius)
      # print(simTime)
      pygame.display.update()
      
Render().make_window()

# position = Body(0, 0)
# velocity = Body(0, 0)
# acceleration = Body(1,0)
# deltaTime = 1
# updatedPos = position.update(deltaTime, acceleration)
# print(updatedPos)

# gravity calculation
# gravi1 = Physics()
# TON618 = Vector(10, 0)
# jupiter = Vector(0, 0)
# grav = gravi1.gravity(TON618, jupiter)
# print("GRAV X")
# print(grav.x)
# print("GRAV Y")
# print(grav.y)
# print("---")

# # Húzás
# def attraction(source, target):
#   x = source[0] - target[0]
#   y = source[1] - target[1]
#   length = sqrt(x**2 + y**2)
#   normalizeX = x / length
#   normalizeY = y / length
#   checkResult = sqrt(normalizeX**2 + normalizeY**2)
#   return f"Hosszúság: {length},\nX Vektorirány: {x}, Y Vektorirány: {y},\nnormalizált X: {normalizeX}, Normalizált Y: {normalizeY}, \nEllenőrzés: {round(checkResult)}"

# blackHole = (0, 0)
# earth = (100, 0)
# print(attraction(blackHole, earth))

# # Gravitáció
# def calculate_gravity_direction(source, target):
#   directionX = source.x - target.x
#   directionY = source.y - target.y #! 1. Kiszámolni a vektor irányt. Tehát x és y irány
#   length = sqrt(directionX**2 + directionY**2) #!!! 2. Kiszámolni a length-et (távolságot)
#   normalizedDirX = directionX / length
#   normalizedDirY = directionY / length #!!! 3. Normalizálni a hosszúságot
#   vectorDirects = Vector(normalizedDirX, normalizedDirY) #!!! 4. Convert to Vectors
#   return vectorDirects # !!!! NAGYON FONTOS HOGY NE TUPLE ADJON VISSZA

# # calculate gravity direction
# b1 = Vector(10, 20)
# b2 = Vector(50, 0)
# b3 = calculate_gravity_direction(b1, b2)
# print(b3.x)
# print(b3.y) # !!! SZIGORÚAN KÜLÖN X ÉS Y

# # Add függvény
# vec1 = Vector(2, 3)
# vec2 = Vector(4, 5)
# vec3 = vec1.add(vec2)
# print(vec3.x, vec3.y)

# # Update
# pos = Vector(100, 50)
# vel = Vector(2, 5)
# acc = Vector(1, 5)

# # planet = (Body(pos, vel))
# # planet.update(1, 2)

# # Normalizálás
# v = Vector(3, 4)
# n = v.normalize()
# print(n.x, n.y)

# # kivonás
# v1 = Vector(10,5)
# v2 = Vector(3,2)
# v3 = v1.subtract(v2)

# #Szorzás
# v = Vector(0.05, 5)
# m = v.multiply(5)
# print("X", m.x, "Y", m.y)

# # normalizálás képlet ha mind a kettőbe van szám
# # (3,4) = √3² + 4² = √25 = 5 tehát 3/5, 4/5 ami = (0.6, 0.8) ellenőrizzük a hosszát √0.6² + 0.8² = √1 ez lesz a vektor hossz