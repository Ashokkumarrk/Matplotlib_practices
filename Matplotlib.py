import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as mpimg
img=mpimg.imread(r"C:/Users/ashok/Downloads/rohit.jpg")
plt.title("Sample Plot")
plt.imshow(img)
plt.axis('off')
plt.show()
x=np.array([0,2,4,6,8])
y=x*2
plt.plot(x,y,marker='o',label="data points",color='r',linestyle='--')
plt.title("Line Plot")
for i in range(0,len(x)):
    plt.annotate(f"({0},{1})", xy=(x[i], y[i]), textcoords="offset points")
             
plt.figure()
plt.show()
y=[0,3,7,2,6]
plt.plot(x,y,marker='o',label="data points")
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

fig,ax=plt.subplots()
ax.plot(x,y,marker='o',label="data points")
ax.set_title("Sample title")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
plt.show()

line plot with multiple lines:

x=[1,2,3,4,5]
y=["ashok","ramya","aruna","vengat","karthi"]
plt.plot(x,y,marker='o',label="data points")
# plt.show()
x1=[1,2,3,4,5]
y2=[1,4,6,8,10]
plt.plot(x1,y2,marker='s',label="data points2")
plt.title("Line Plot with Multiple Lines")
plt.legend()
plt.fill_between(x, y, y2, color='gray', alpha=0.3)
plt.show()

# Bar Plot:

ashok=[5,7,3,8,4]
years=[2001,2000,2004,2002,2003]
vengat=[4,5,6,3,8]
aruna=[7,3,5,6,2]
karthi=[3,6,2,4,5]
plt.bar(x,ashok,color='y',label="Bar plot 1",width=0.4)
plt.title("Bar Plot Example")
# plt.show()
# multiple bar plot:
plt.bar(x,ramya,color='r',label="Bar plot 2",width=0.4)
plt.legend()
plt.show()
i=[100,200,150,20,170]
np.arange(len(i))
plt.bar((0,1,2,3,4),ashok,color='g',label="ashok",width=0.25)
plt.legend()
plt.show()
plt.bar((0.25,1.25,2.25,3.25,4.25),karthi,color='y',label="karthi",width=0.25)
plt.bar((0.5,1.5,2.5,3.5,4.5),vengat,color='r',label="vengat",width=0.25)
plt.xlabel("Years")
plt.ylabel("Values")
plt.title("Multiple Bar Plot")
plt.xaxis.set_ticklabels(['2001','2000','2004','2002','2003'])
plt.legend()
plt.xticks([0.25,1.25,2.25,3.25,4.25],['Ashok','Ramya','Venkat','Karthi','Aruna'])
plt.show()

 Pie Chart://
 
labels=['Ashok','Ramya','Aruna','Vengat','Karthi']
sizes=[25,30,15,10,20]
colors=['gold','lightcoral','lightskyblue','lightgreen','orange']
explode=(0.1,0,0,0,0)  # explode 1st slice
plt.pie(sizes,explode=explode,labels=labels,colors=colors,autopct='%1.1f%%',shadow=True,startangle=140)    # what is autopct ?
plt.title("Pie Chart Example")
plt.show()

Histogram://

data=np.random.randn(1000)
plt.hist(data,bins=30,color='blue',alpha=0.7)
plt.title("Histogram Example")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
f=plt.figure()l
ax=plt.axes(projection='3d')
plt.show()
what is linspace in numpy ?

Scatter Plot://
(3D):
x=np.linspace(0,1,100)
z=x*np.sin(25*x)
y=x*np.cos(25*x)
a=ax.scatter3D(x,y,z)
a=ax.plot3D(y,z,x, 'green')
plt.show()
print(x)

y=np.sin(x)
z=np.cos(x)

plot3D:
a=plt.figure()
a=ax=plt.axes(projection='3d')
a=ax.plot3D(x,y,z, 'green')
plt.show()
