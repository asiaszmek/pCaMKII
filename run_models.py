import numpy as np
import bionetgen as bngl
t_init = 3000
new_t_init = 300
for l in range(8):
    inp = np.loadtxt("model_RyR2CaM_1.2_um_dend_spine_1EPSP_1_stim_Ca_trial%d_sa1[0]_molcount.txt" %l, skiprows=1)
    with open("ctrl_model.bngl", "r") as f:
        bngl_text = f.read()

    actions = []


    dt = inp[1, 0] - inp[0, 0]
    idx_1 = int(t_init*dt)
    window = 100
    mean, std = inp[:idx_1, 1].mean(), inp[:idx_1, 1].std()
    t_end = t_init
    for i, row in enumerate(inp[int(t_init*dt):-1]):
        new_mean, new_std = inp[idx_1+i+1-window:idx_1+1+i, 1].mean(),inp[idx_1+i+1-window:idx_1+1+i, 1].std()
        
        if new_mean < mean+std:
            if row[0] > t_init+200:
                t_end = row[0]
                break
            else:
                t_start = row[0]
    idx_start = int(t_start*dt)
    idx_end = int(t_end*dt)
    t_end = t_end - t_init + new_t_init
    t_start = t_start - t_init + new_t_init


    val = int(mean)
    actions.append(f'setConcentration("Ca()", {val})')
    actions.append(
        f'simulate({{method=>"nf", gml=>100000, t_end=>{t_start}, n_steps=>{t_start}, print_functions=>1, continue=>0}})'
    )
   
    
    for row in inp[idx_start:idx_end+1]:
        t_next = row[0] + dt
    
        # NFsim requires integer counts for species concentrations
        val = row[1]
        print(val)
        # Update the unbound species count at the start of this interval
        actions.append(f'setConcentration("Ca()", {val})')
        # Run NFsim for this time slice (no generate_network needed)
        actions.append(
            f'simulate({{method=>"nf", gml=>100000, t_end=>{t_next}, n_steps=>1, print_functions=>1, continue=>1}})'
        )

    val = int(mean)
    t_end += 5000
    #actions.append(f'setConcentration("Ca()", {val})')
    actions.append(
        f'simulate({{method=>"nf", gml=>100000, t_end=>{t_end}, n_steps=>5000, print_functions=>1, continue=>1}})'
    )
    with open("ctrl_1_pulse_no_SA_just_ER_1_stim_%d.bngl" %l, "w") as f:
         f.write(bngl_text + "\n" + "\n".join(actions))

    # Run via PyBioNetGen
    result = bngl.run("ctrl_1_pulse_no_SA_just_ER_1_stim_%d.bngl" %l, out="ctrl")
    gdat = result["nfsim_driven"]

    
