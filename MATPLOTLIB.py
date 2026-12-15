import matplotlib.pyplot as plt
x=['amazon','IBM','google']
y=[5,6,7]
plt.plot(x,y) #USE TO JOIN THE ;INES
# plt.scatter(x,y) #USE TO PLOT THE POINTS
# plt.bar(x,y) #categorical values comparison
# plt.barh(x,y) #horizontal block 
# plt.hist(x,y) #distribution of data 
# plt.pie(x,y) #percentage distribution 
# plt.xlabel and y label title (changeing the names)
# plt.Subplot() #Subplot of graphs
# plt.figure #help to create multiple graph 
# plt.grid() #apply grid to the graph
# plt.savefile 
# plt.pie(y,labels=x,startangle=180,colors=['green','blue','red'],explode=[0,0,0.25],shadow=True)
plt.xlabel("Companies")
plt.ylabel("Sales")
plt.title("GRAPH")
plt.show()