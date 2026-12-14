import json
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,RegularPolygon
with open("Milestone1_input.json","r") as f:
    data = json.load(f)
for die in data:
    care_areas = die["care_areas"]
    figure,ax = plt.subplots()
    for area in care_areas:
        x,y,w,h = area
        rectangle = Rectangle((x,y),w,h,color = "green")
        ax.add_patch(rectangle)
    plt.xlim([-10000, 10000])
    plt.ylim([-10000, 10000])
    plt.show()
