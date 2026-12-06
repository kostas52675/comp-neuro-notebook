
from turtle import color
import numpy as np
from numpy import arange, linspace
import matplotlib.pyplot as plt
import numpy
from matplotlib.animation import FuncAnimation, PillowWriter



z=numpy.arange(-1.5,1.5,0.01 )
k=None
r=500
k_values = [0, 100, 200]
colors = ['tab:blue', 'tab:orange', 'tab:green'] 
k_values2=linspace(-200, 200, 400)
""""
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))



for k, color in zip(k_values, colors): 
    fz = -z**3 + 0.001*r*z + 0.001*k
    ax1.plot(z, fz, color=color, label=f"k = {k}")
    p=np.poly1d([-1, 0, 0.001*r, 0.001*k])
    root_of_poly = p.r
    for root in root_of_poly:
        if np.isreal(root):
            Fz=-3*root**2 + 0.001*r
            if Fz < 0:
                ax1.plot(root.real, 0, 'o', color=color, markerfacecolor=color, markeredgecolor=color)
            else:
                ax1.plot(root.real, 0, 'o', color=color, markerfacecolor='none', markeredgecolor=color)
    

for k in k_values2:
    p=np.poly1d([-1, 0, 0.001*r, 0.001*k])
    root_of_poly = p.r
    for root in root_of_poly:
        if np.isreal(root):
            Fz=-3*root**2 + 0.001*r
            if Fz < 0:
                ax2.plot(k, root.real, '.', color='black', markersize=5)
            else:
                ax2.plot(k, root.real, '.', color='gray', markersize=2)


k_values3 = [0, 100, 125, 200]

for k in k_values3:
    fig, (ax3, ax4) = plt.subplots(1, 2, figsize=(10, 5))
    fz = -z**3 + 0.001*r*z + 0.001*k
    ax3.plot(z, fz, color='black', label=f"k = {k}")
    p=np.poly1d([-1, 0, 0.001*r, 0.001*k])
    root_of_poly = p.r
    for root in root_of_poly:
        if np.isreal(root):
            Fz=-3*root**2 + 0.001*r
            if Fz < 0:
                ax3.plot(root.real, 0, 'o', color='black', markerfacecolor='black', markeredgecolor='black')
            else:
                ax3.plot(root.real, 0, 'o', color='black', markerfacecolor='none', markeredgecolor='black')
    for K in k_values2:
        p=np.poly1d([-1, 0, 0.001*r, 0.001*K])
        root_of_poly = p.r
        for root in root_of_poly:
            if np.isreal(root):
                Fz=-3*root**2 + 0.001*r
                if Fz < 0:
                    ax4.plot(K, root.real, '.', color='black', markersize=5)
                else:
                    ax4.plot(K, root.real, '.', color='gray', markersize=2)
    ax3.axhline(y=0, color='black', lw=1)
    ax3.set_title(f"Ταχύτητα ż = f(z) για k={k} (r = 500)")
    ax3.set_xlabel("z")
    ax3.set_ylabel("ż")
    ax3.legend()

    ax4.set_title("Bifurcation diagram (r = 500)")
    ax4.set_xlabel("Driving parameter (k)")
    ax4.set_ylabel("System state (z)")


ax1.axhline(y=0, color='black', lw=1)
ax1.set_title("Ταχύτητα ż = f(z) για τρεις τιμές του k (r = 500)")
ax1.set_xlabel("z")
ax1.set_ylabel("ż")
ax1.legend()

ax2.set_title("Bifurcation diagram (r = 500)")
ax2.set_xlabel("Driving parameter (k)")
ax2.set_ylabel("System state (z)")


plt.show()

"""

k=200
fig, (ax5, ax6) = plt.subplots(1, 2, figsize=(10, 5))
fz = -z**3 + 0.001*r*z + 0.001*k
ax5.plot(z, fz, color='black', label=f"k = {k}")
p=np.poly1d([-1, 0, 0.001*r, 0.001*k])
root_of_poly = p.r
real_roots=[]
for root in root_of_poly:
    if np.isreal(root):
        Fz=-3*root**2 + 0.001*r
        if Fz < 0:
            real_roots.append(root.real)
            ax5.plot(root.real, 0, 'o', color='black', markerfacecolor='black', markeredgecolor='black')
        else:
            ax5.plot(root.real, 0, 'o', color='black', markerfacecolor='none', markeredgecolor='black')
zNow=min(real_roots)
intial_pos=zNow
for K in k_values2:
    p=np.poly1d([-1, 0, 0.001*r, 0.001*K])
    root_of_poly = p.r
    for root in root_of_poly:
        if np.isreal(root):
            Fz=-3*root**2 + 0.001*r
            if Fz < 0:
                ax6.plot(K, root.real, '.', color='black', markersize=5)
            else:
                ax6.plot(K, root.real, '.', color='gray', markersize=2)
ax5.axhline(y=0, color='black', lw=1)
ax5.set_title(f"Ταχύτητα ż = f(z) για k={k} (r = 500)")
ax5.set_xlabel("z")
ax5.set_ylabel("ż")
ax5.legend()

ax6.set_title("Bifurcation diagram (r = 500)")
ax6.set_xlabel("Driving parameter (k)")
ax6.set_ylabel("System state (z)")

dot_flow,=ax5.plot(zNow, -zNow**3 + 0.001*r*zNow + 0.001*k, 'ro')
dot_bif,=ax6.plot(k, zNow, 'ro')
time_text = ax5.text(-1.4, -2.5, 'time toreturn', fontsize=10, color='red', ha='left', va='bottom')


returned_frame = None
def update(frame):
    global zNow
    global time_text
    global returned_frame

    if frame==30:
        zNow=zNow+0.15
    for i in range(0,15):
        zNow=zNow+0.01*(-zNow**3 + 0.001*r*zNow + 0.001*k)
        if frame>30 and returned_frame==None and abs(zNow-intial_pos)<0.01:
            returned_frame=frame 
    if frame<30:
        time_text.set_text(f'Time to return: περιμένει push')
    else:
        time_text.set_text(f'Time to return: {frame-30}')
    if returned_frame!=None:
        time_text.set_text(f'Time to return: {returned_frame-30}')  
    # frame is the current step index
    dot_flow.set_data([zNow], [-zNow**3 + 0.001*r*zNow + 0.001*k])
    dot_bif.set_data([k], [zNow])


    return dot_flow, dot_bif, time_text

# Step 5: Create animation
ani = FuncAnimation(
    fig,            # Figure object
    update,         # Function to update each frame
    frames=300,     # Number of frames
    blit=True,      # Only redraw parts that changed
    interval=50     # Delay between frames in ms
)

ani.save(f"csd_k{k}.gif", writer=PillowWriter(fps=20))
print(f"Αποθηκεύτηκε: csd_k{k}.gif")

plt.show()