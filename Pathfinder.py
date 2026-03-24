from Data import G, building_nodes, img #G is the graph, building_nodes is the closest nodes to each building, img is the campus background for the plot (If we can get it to work)
import osmnx as om
import math
import matplotlib.pyplot as plot
import heapq
import time

def Pathfinder(origin: str, dest: str):
    origin_node = building_nodes[origin]
    dest_node = building_nodes[dest]
    
    start_time = time.perf_counter()
    a_route, a_iterations = AstarSearchPath(origin_node, dest_node)
    end_time = time.perf_counter()
    a_runtime = end_time - start_time
   
    
    start_time = time.perf_counter()
    g_route, g_iterations = GreedySearchPath(origin_node, dest_node)
    end_time = time.perf_counter()
    g_runtime = end_time - start_time
   

    start_time = time.perf_counter()
    d_route, d_iterations = DijkstraShortestPath(origin_node, dest_node)
    end_time = time.perf_counter()
    d_runtime = end_time - start_time

    return a_route, g_route, d_route, a_runtime, g_runtime, d_runtime, a_iterations, g_iterations, d_iterations

def CalculateHeuristic(current_node, dest_node) -> int: # Use Euclidean distance for heuristic
    x1 = G.nodes[current_node]['x'] # Longitutde
    y1 = G.nodes[current_node]['y'] # Latitude
    x2 = G.nodes[dest_node]['x']
    y2 = G.nodes[dest_node]['y']
    # Converting Degrees to Meters
    dx = (x2-x1) * 111320 * math.cos(math.radians((y1+y2)/2))
    dy = (y2-y1) * 110540

    return math.sqrt(dx**2 + dy**2)
    #return math.sqrt((x2-x1)**2 + (y2-y1)**2)

def AstarSearchPath(origin, dest) -> list: # A* search algorithm, returns a list of edges of the chosen route
    iterations = 0
    # Priority queue and push the origin
    pq = []
    heapq.heappush(pq, (0, origin))
    # How we reached a node
    came_from = {origin: None}
    # Best known path distance from origin to node
    g_cost = {origin: 0}

    closed = []
    
    while pq:
        iterations += 1
        # Pop node with the smallest f_cost
        _, curr_node = heapq.heappop(pq)
        if curr_node in closed:
            continue
        closed.append(curr_node)
        if curr_node == dest:
            break

        for neighbor in G.neighbors(curr_node):
            # Get edge length
            edge_len = G[curr_node][neighbor][0].get('length',1)
            # New g_cost if using edge
            new_cost = g_cost[curr_node] + edge_len

            # If neighbor has no g_cost or if there's a better route
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                # Calclulate f_cost
                f_cost = new_cost + CalculateHeuristic(neighbor, dest)
                # Push neighbor into queue
                heapq.heappush(pq, (f_cost, neighbor))
                came_from[neighbor] = curr_node

    # Reconstruct path
    route = []
    cur = dest
    while cur is not None:
            route.append(cur)
            cur = came_from.get(cur)
    
    return route[::-1], iterations


def GreedySearchPath(origin, dest) -> list: # Greedy algorithm, returns a list of edges of the chosen route
    iterations = 0 
    pq = []
    heapq.heappush(pq, (CalculateHeuristic(origin, dest), origin))

    came_from = {origin: None}
    visited = set()

    while pq:
        iterations += 1
        _, curr_node = heapq.heappop(pq)
        if curr_node == dest:
            break
        visited.add(curr_node)

        for neighbor in G.neighbors(curr_node):
            if neighbor not in visited:
                h = CalculateHeuristic(neighbor, dest)
                heapq.heappush(pq, (h, neighbor))
                
                if neighbor not in came_from:
                    came_from[neighbor] = curr_node

    # reconstruct path
    route = []
    cur = dest
    while cur is not None:
        route.append(cur)
        cur = came_from.get(cur)

    return route[::-1], iterations

def DijkstraShortestPath(origin, dest) -> list: # Dijkstra's shortest path, returns a list of edges of the chosen route
    iterations = 0
    # Priority queue and push the origin
    pq = []
    heapq.heappush(pq, (0,origin))
    # Dictionary to hold distances
    dist = {origin: 0}
    came_from = {origin : None}

    while pq:
        iterations += 1
        curr_dist, curr_node = heapq.heappop(pq)
        if curr_dist > dist[curr_node]:
            continue
        if curr_node == dest:
            break
        
        # Explore all neighbors
        for neighbor in G.neighbors(curr_node):
            edge_len = G[curr_node][neighbor][0].get('length', 1)
            new_dist = curr_dist + edge_len
            
            # If neighbor had no dist yet OR we found a shorter one
            if neighbor not in dist or new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                came_from[neighbor] = curr_node
                # Push updated distance into priority queue
                heapq.heappush(pq, (new_dist, neighbor))

    # Reconstruct path
    route = []
    cur = dest
    while cur is not None:
            route.append(cur)
            cur = came_from.get(cur)
    
    return route[::-1], iterations


def GetRouteDistance(route: list) -> float: # Takes list of edges, returns the actual distance of the route (Not Euclidean)
    total = 0.0
    for i in range(len(route)-1):
        u = route[i]
        v = route[i+1]
        length = G[u][v][0].get('length',1)
        total += length
    return total

def plotRoutes(a_route: list, g_route: list, d_route: list): # Takes Astar route, and Greedy route, returns a plot of the routes. To calculate arrival time, use the total distance / 1.2-1.4 which is the average meter per second walking
    # fig, ax = om.plot_graph(G, show=False, close=False)
    # #A*
    # ax.plot([G.nodes[n]['x'] for n in a_route],[G.nodes[n]['y'] for n in a_route], linewidth=4, color="red", alpha=0.8, linestyle='-', label="A* Route")
    # #Greedy
    # ax.plot([G.nodes[n]['x'] for n in g_route],[G.nodes[n]['y'] for n in g_route], linewidth=4, color="blue", alpha=0.8, linestyle='--', label="Greedy Route")
    # #Dijkstra
    # ax.plot([G.nodes[n]['x'] for n in d_route],[G.nodes[n]['y'] for n in d_route], linewidth=4, color="green", alpha=0.8, linestyle=':', label="Dijkstra's Route")

    # ax.legend()
    # plot.show()

    om.plot_graph_route(G, a_route, route_color="red", route_alpha=0.9, route_linewidth=3)
    om.plot_graph_route(G, g_route, route_color="blue", route_alpha=0.9, route_linewidth=3)
    om.plot_graph_route(G, d_route, route_color="green", route_alpha=0.9, route_linewidth=3)
    
if __name__ == "__main__":
    origin, dest = "Luddy Hall", "Optometry Building"
    a_route, a_iterations = AstarSearchPath(building_nodes[origin], building_nodes[dest])
    d_route, d_iterations = DijkstraShortestPath(building_nodes[origin], building_nodes[dest])
    g_route, g_iterations = GreedySearchPath(building_nodes[origin], building_nodes[dest])
    plotRoutes(a_route, g_route, d_route)
    

#Choose origin and destination from this list of building names
# building_names = ['Auditorium', 'Ballantine Hall', 'Bill Garrett Fieldhouse', 'Biology Building', 'Bryan Hall', 'Cedar Hall', 'Chemistry', 'Classroom-Office Building', 'East Studio Building', 'Eigenmann Hall', 'Ernie Pyle Hall', 'Eskenazi School/Mies Van Der Rohe Building', 
#                  'Eskenazi Wood and Metal Shop', 'Ferguson International Center', 'Fine Arts', 'Forest Quad', 'Frances Marshall Black Culture Center', 'Franklin Hall', 'Geological Sciences', 'Global & International Studies Building', 'Godfrey Grad & Exec Ed Ctr', 'Goodbody Hall', 
#                  'Griggs Lounge', 'Hodge Hall', 'Hutton Honors College', 'IU Cinema', 'Indiana Memorial Union Building', 'Kirkwood Hall', 'Kirkwood Observatory', 'Lilly Library', 'Lindley Hall', 'Lowell E. Baier Hall', 'Luddy Center for Artificial Intelligence', 'Luddy Hall', 'Mason Hall', 
#                  'Maxwell Hall', 'Memorial Hall', 'Merrill Hall', 'Morrison Hall', 'Multidisciplinary Science Building II', 'Music Library and Recital Center', 'Music Practice', 'Musical Arts Center', 'Myers Hall', 'Myles Brand Hall', "O'Neill School of Public and Environmental Affairs", 'Optometry Building', 
#                  'Owen Hall', 'Psychology', 'Radio-Television Center', 'Rawles Hall', 'Read Hall', 'School of Public Health', 'Sidney & Lois Eskenazi Museum of Art', 'Simon Hall', 'Spruce Hall', 'Student Building', 'Student Health Center', 'Student Services', 'Swain East', 'Swain West', 'Sycamore Hall', 
#                  'Teter Quad', 'Wells Library', 'Wendell W. Wright Education Building', 'Wilkie Quad', 'Woodburn Hall', 'Wright Quad', 'Wylie Hall']

