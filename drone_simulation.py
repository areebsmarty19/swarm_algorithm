import matplotlib.pyplot as plt 
import time

def d_group(name, start_x, start_z, speed_x, speed_z):
    print("Simulation Starting for : ", name)

    master_pos = [start_x, 0, start_z]

    slave_offsets = [
        [2, 0, 0],  
        [-2, 0, 0],
        [4, 0, 0],
        [-4, 0, 0],
        [0, -2, -1]
    ]
    
    slave_colors = ['red', 'green', 'orange', 'purple', 'brown']

    hist_m_x = []
    hist_m_z = []
    
    hist_s_x = [[], [], [], [], []]
    hist_s_z = [[], [], [], [], []]

    for step in range(1, 11):
        master_pos[0] += speed_x
        master_pos[2] += speed_z

        hist_m_x.append(master_pos[0])
        hist_m_z.append(master_pos[2])

        print(f"Master Position: ",master_pos)
        
        for i in range(5):
            s_x = master_pos[0] + slave_offsets[i][0]
            s_y = master_pos[1] + slave_offsets[i][1]
            s_z = master_pos[2] + slave_offsets[i][2]

            hist_s_x[i].append(s_x)
            hist_s_z[i].append(s_z)

            print(f"Slave : ",i+1," Position : [",{s_x}, {s_y}, {s_z},"]")
        
        time.sleep(0.1)

    print(f"\nGenerating Graph for ... ",name)

    plt.figure(figsize=(10, 6))
    
    plt.plot(hist_m_x, hist_m_z, label="Master Drone", color="blue", linewidth=3, marker="o")
    
    for i in range(5):
        plt.plot(hist_s_x[i], hist_s_z[i], 
                 label=f"Slave {i+1}", 
                 color=slave_colors[i], 
                 linestyle="--", 
                 marker="o", 
                 alpha=0.7)
    
    plt.title(f"Swarm Formation: {name} (Side View)")
    plt.xlabel("Distance (X)")
    plt.ylabel("Altitude (Z)")
    plt.grid(True)
    plt.legend()
    
    plt.show()

d_group("Drone1", start_x=0, start_z=0, speed_x=1, speed_z=1)
d_group("Drone2", start_x=100, start_z=0, speed_x=-1, speed_z=1)
