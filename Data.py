import osmnx as om #pip install osmnx
from PIL import Image
import shapely as geom
import networkx as nx

try:
    G = om.load_graphml("trimmedCampus.graphml")
except FileNotFoundError:
    print("Graphml not found")

#om.plot_graph(G, figsize=[8,8])

boundary = [ #[Latitude, Longitude]
    #henderson and atwater 
    [39.163182, -86.527271],
    #7th and indiana corner
    [39.168589, -86.527093],
    #7th and woodlawn
    [39.168539, -86.523552],
    #woodlawn train track
    [39.174564, -86.52354],
    #eagleson train track
    [39.173135, -86.515557],
    #union train track
    [39.172053, -86.509523],
    #jefferson and 10th
    [39.171368, -86.50726],
    #7th and jefferson
    [39.168231, -86.507212], 
    #7th and union
    [39.168155, -86.50942],
    #3rd and union
    [39.164213, -86.509404],
    #3rd and eagleson
    [39.164195, -86.516335],
    #Atwater eagleson
    [39.163065, -86.516368]
]

# Trimming the borders
# polygon = geom.Polygon([long,lat] for lat,long in boundary)
# G_sub = om.truncate.truncate_graph_polygon(G,polygon,truncate_by_edge=False)
# om.save_graphml(G_sub, '/Users/ericlewis/Desktop/School/FA25/B351/Project/trimmedCampus.graphml')

buildings = { #Building name: Latitude, Longitude
    'Cedar Hall' : [39.170581, -86.509767],
    'Auditorium' : [39.168464, -86.518431],
    'Student Health Center' : [39.172111, -86.515121],
    'Ballantine Hall' : [39.166175, -86.521307],
	'Bryan Hall' : [39.166129, -86.526532],
	'Classroom-Office Building' : [39.163818, -86.523809],
	'Godfrey Grad & Exec Ed Ctr' : [39.1727, -86.519409],
	'Chemistry' : [39.166053, -86.522807],
	'IU Cinema' : [39.168616, -86.517437],
	'Eskenazi Wood and Metal Shop' : [39.174163, -86.52385],
	'Student Services' : [39.16923, -86.508547],
	'Wendell W. Wright Education Building' : [39.167274, -86.512425],
	'Eigenmann Hall' : [39.171064, -86.508802],
	'Ferguson International Center' : [39.169214, -86.515709],
	'Ernie Pyle Hall' : [39.168208, -86.522866],
	'Fine Arts' : [39.168917, -86.518966],
	'Franklin Hall' : [39.166916, -86.526483],
	'Forest Quad' : [39.165127, -86.51246],
	'Sidney & Lois Eskenazi Museum of Art' : [39.169016, -86.519664],
    'Global & International Studies Building' : [39.170123, -86.517446],
	'Goodbody Hall' : [39.165369, -86.520368],
	'Bill Garrett Fieldhouse' : [39.169051, -86.521569],
	'Griggs Lounge' : [39.171012, -86.511369],
	'Geological Sciences' : [39.17191, -86.521842],
	'Hodge Hall' : [39.172039, -86.518512], 
	'Hutton Honors College' : [39.168749, -86.52405],
	'Myles Brand Hall' : [39.171977, -86.523113],
	'Luddy Hall' : [39.172863, -86.523086],
	'Biology Building' : [39.165086, -86.521256],
	'East Studio Building' : [39.164805, -86.515616],
	'Kirkwood Hall' : [39.165964, -86.523659],
	'Lindley Hall' : [39.165344, -86.523711],
	'Wells Library' : [39.17104, -86.516793],
	'Lilly Library' : [39.168018, -86.518995],
	'Luddy Center for Artificial Intelligence' : [39.173536, -86.522071],
	'Lowell E. Baier Hall' : [39.164955, -86.52646],
	'Musical Arts Center' : [39.166597, -86.517081],
	'Memorial Hall' : [39.164769, -86.519676],
	'Morrison Hall' : [39.165486, -86.5197],
	'Mason Hall' : [39.167895, -86.510013],
	'Merrill Hall' : [39.164679, -86.518263],
	'Maxwell Hall' : [39.166964, -86.524765],
	'Myers Hall' : [39.164687, -86.522379],
	'Kirkwood Observatory' : [39.165724, -86.526036],
	'Optometry Building' : [39.16292, -86.523344],
	'Owen Hall' : [39.166894, -86.52387],
	'Music Practice' : [39.163831, -86.519412],
	'School of Public Health' : [39.169182, -86.521564],
	'O\'Neill School of Public and Environmental Affairs' : [39.171991, -86.51765],
	'Psychology' : [39.171986, -86.520393],
	'Spruce Hall' : [39.165502, -86.511965],
	'Read Hall' : [39.166081, -86.514892],
	'Rawles Hall' : [39.164652, -86.523471],
	'Multidisciplinary Science Building II' : [39.172925, -86.520686],
	'Student Building' : [39.167036, -86.525569], 
	'Swain East' : [39.164731, -86.524261],
	'Simon Hall' : [39.165176, -86.522259],
	'Music Library and Recital Center' : [39.165206, -86.517199],
	'Swain West' : [39.164747, -86.525169],
	'Sycamore Hall' : [39.165231, -86.518945],
	'Teter Quad' : [39.170491, -86.513082],
    'Frances Marshall Black Culture Center' : [39.168252, -86.516509],
	'Radio-Television Center' : [39.169137, -86.518659],
	'Indiana Memorial Union Building' : [39.167786, -86.524],
	'Eskenazi School/Mies Van Der Rohe Building' : [39.169135, -86.516594],
	'Woodburn Hall' : [39.168151, -86.520038],
	'Wilkie Quad' : [39.166166, -86.510594],
	'Wright Quad' : [39.170731, -86.51478],
	'Wylie Hall' : [39.166499, -86.523689]
}
#Use coordinates to find the nearest node to then use for the pathfinder

building_nodes = {} #nodes closest to each building
for name in buildings:
    coords = buildings.get(name)
    nearest_node = om.distance.nearest_nodes(G,coords[1],coords[0])
    building_nodes[name] = nearest_node

img = Image.open("/Users/ericlewis/Desktop/School/FA25/B351/B351ProjectCode/Campus2.png") #Replace file path

if __name__ == "__main__":	
	origin = building_nodes['Luddy Hall']
	dest = building_nodes['Wilkie Quad']

	route = nx.shortest_path(G,origin,dest,weight="length")
	route_length = nx.shortest_path_length(G,origin,dest,weight="length")



