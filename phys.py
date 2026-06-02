import math

class Force:
	def __init__(self,magnitude,direction):
		self.magnitude = magnitude
		self.direction = direction

class Object: 
	def __init__(self, name, mass,x,y):
		self.x = x
		self.y = y
		self.name=name
		self.mass = mass
		self.forces = []

	def netForces(self,forces):
		x1 = 0
		y1 = 0

		for f in forces:
			
		retForce = Force()

