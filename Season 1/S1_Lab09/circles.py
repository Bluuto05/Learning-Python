from math import pi
class Circle:
    def __init__(self, radius, xpos, ypos, name):
        self.radius=radius
        self.xpos=xpos
        self.ypos=ypos
        self.name=name
        
    def get_area(self):
        return pi*self.radius**2

    def get_circumference(self):
        return pi*2*self.radius

    def dist_to_origin(self):
        return ((self.xpos**2+self.ypos**2)**(1/2))

    def dist_to_center(self,other):
        return(self.xpos-other.xpos)**2+ (self.ypos-other.ypos)**2

    def is_inside(self, other_circle):
        return (self.dist_to_center(other_circle)+self.radius<=other_circle.radius)

    def is_overlap(self,other_circle):
        return self.dist_to_center(other_circle) < self.radius+other_circle.radius
    