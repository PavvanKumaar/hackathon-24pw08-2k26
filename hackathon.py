#find the minimum most bottom left corner for the given rectangles
#we start the searching from the bottom left by aligning a hexagons bottom left with it
#with the bottom left to center distance we can find the center of the hexagon
import json
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,RegularPolygon
import numpy as np
with open("Milestone1_input.json","r") as f:
    data = json.load(f)
class CareArea:
    def __init__(self,x,y,w,h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
    @property
    def corners(self):
        return [(self.x,self.y),(self.x+self.w,self.y),(self.x,self.y+self.h),(self.x+self.w,self.y+self.h)]
'''
class Hexagon:
    def __init__(self,cx,cy):
        self.cx = cx
        self.cy = cy
    @property
    def corners(self):
'''
all_testcase = []
i = -1
for die in data:
    care_areas = []
    '''for die in data:'''
    '''die = data[0]'''
    for area in die["care_areas"]:
        x,y,w,h = area
        care_areas.append(CareArea(x,y,w,h))
    care_areas = sorted(care_areas, key = lambda area:area.x)
    visited_care_areas = set()
    side = die["side"]
    error = die["stage_error"]
    target = die["coverage_target"]
    #1
    visited = set()
    j = 0
    for least_care_area in care_areas:
        if least_care_area in visited_care_areas:
            continue
        initial_center = (round(least_care_area.x + side/2,6),round(least_care_area.y + side*(math.sqrt(3))/2,6))
        visited.add(initial_center)
        hexagon_centers = [initial_center]
        while hexagon_centers:
            center = hexagon_centers.pop()
            #check if any of the hexagonal corners in any of the care areas
            center_x,center_y = center
            children = [(center_x,center_y+(math.sqrt(3))*side),(center_x+3*side/2,center_y+(math.sqrt(3))*side/2),(center_x+3*side/2,center_y-(math.sqrt(3))*side/2)]
            for child_x,child_y in children:
                cx,cy = round(child_x,6),round(child_y,6)
                if (cx,cy) not in visited:
                    corners = [(cx-side,cy),(cx+side,cy),(cx-side/2,cy+((math.sqrt(3))*side/2)),(cx+side/2,cy+((math.sqrt(3))*side/2)),(cx+side/2,cy-((math.sqrt(3))*side/2)),(cx-side/2,cy-((math.sqrt(3))*side/2))]
                    for corner in corners:
                        x,y = corner
                        for area in care_areas:
                            bl,br,tl,tr = area.corners
                            if x>=tl[0] and y<=tl[1] and y>=br[1] and x<=br[0]:
                                if (cx,cy) not in visited:
                                    hexagon_centers.append((cx,cy))
                                    visited.add((cx,cy))
                                visited_care_areas.add(area)
                    for area in care_areas:
                        for corner in area.corners:
                            x,y = corner
                            if x>=corners[0][0] and x<= corners[1][0] and y<= corners[2][1] and y>=corners[4][1]:
                                if (cx,cy) not in visited:
                                    hexagon_centers.append((cx,cy))
                                    visited.add((cx,cy))
                                    print(x,y)
                                visited_care_areas.add(area)
    print(len(visited))
    all_testcase.append(list(visited))
    '''
    fig, ax = plt.subplots()
    care_areas = die["care_areas"]
    for area in care_areas:
        x,y,w,h = area
        rectangle = Rectangle((x,y),w,h,color = "green")
        ax.add_patch(rectangle)
    for cx,cy in list(visited):
        hexagon = RegularPolygon(
            xy=(cx, cy),
            numVertices=6,        # 6 sides for a hexagon
            radius=(math.sqrt(3))*side/2,           # Distance from center to each vertex
            orientation=np.pi/6,
            facecolor='skyblue',
            edgecolor='navy',
            linewidth=2
        )

        ax.add_patch(hexagon)
    plt.xlim([-10000, 10000])
    plt.ylim([-10000, 10000])
    plt.show()
    '''

with open("output.json","w") as o:
    json.dump(all_testcase,o)