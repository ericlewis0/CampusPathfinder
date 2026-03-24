from Data import G, building_nodes
import Pathfinder
import random
import numpy as np

#A* Results
astar_runtimes = []
astar_iterations = []
astar_routes = []
astar_distances = []

#Greedy Results
greedy_runtimes = []
greedy_iterations = []
greedy_routes = []
greedy_distances = []

#Dijkstra Results
dijkstra_runtimes = []
dijkstra_iterations = []
dijkstra_routes = []
dijkstra_distances = []

def AstarAnalysis(route,runtime,iterations):
    astar_runtimes.append(runtime)
    astar_distances.append(Pathfinder.GetRouteDistance(route))
    astar_iterations.append(iterations)
    astar_routes.append(route)

def GreedyAnalysis(route,runtime,iterations):
    greedy_runtimes.append(runtime)
    greedy_distances.append(Pathfinder.GetRouteDistance(route))
    greedy_iterations.append(iterations)
    greedy_routes.append(route)


def DijkstraAnalysis(route, runtime, iterations):
    dijkstra_runtimes.append(runtime)
    dijkstra_distances.append(Pathfinder.GetRouteDistance(route))
    dijkstra_iterations.append(iterations)
    dijkstra_routes.append(route)

for i in range(1000):
    print(f"Starting {i}/1000")
    # Randomizing choice of origins and destinations
    origin = random.choice(list(building_nodes.keys()))
    dest = random.choice(list(building_nodes.keys()))
    a_route, g_route, d_route, a_runtime, g_runtime, d_runtime, a_iterations, g_iterations, d_iterations = Pathfinder.Pathfinder(origin, dest)
    # Add results to their respective lists whilst finding the averages and print results
    AstarAnalysis(a_route,a_runtime,a_iterations)
    GreedyAnalysis(g_route,g_runtime,g_iterations)
    DijkstraAnalysis(d_route,d_runtime,d_iterations)
    print(f"Completed {i}/1000")
    
print(f"A* Search: \n\t Average runtime: {np.average(astar_runtimes)} \n\t Average distance per route: {np.average(astar_distances)} \n\t Average number of iterations: {np.average(astar_iterations)}")
print(f"Greedy Best First Search: \n\t Average runtime: {np.average(greedy_runtimes)} \n\t Average distance per route: {np.average(greedy_distances)} \n\t Average number of iterations: {np.average(greedy_iterations)}")
print(f"Dijkstra's Algorithm: \n\t Average runtime: {np.average(dijkstra_runtimes)} \n\t Average distance per route: {np.average(dijkstra_distances)} \n\t Average number of iterations: {np.average(dijkstra_iterations)}")





