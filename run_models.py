import numpy as np
import bionetgen as bngl

inp = np.loadtxt("model_RyR2CaM_RyR3CaM_1.2_um_dend_spine_4EPSP_100Hz_1_stim_Ca_trial0_sa1[0]_molcount.txt", skiprows=1)
print(inp.shape)
with open("ctrl_model.bngl", "r") as f:
    bngl_text = f.read()

actions = []
for i, row in enumerate(inp[:-1]):
    t_next = inp[i+1, 0]
    print(t_next)
    # NFsim requires integer counts for species concentrations
    val = int(row[1])
    cont = 1 if i > 0 else 0
    
    # Update the unbound species count at the start of this interval
    actions.append(f'setConcentration("Ca()", {val})')
    
    # Run NFsim for this time slice (no generate_network needed)
    actions.append(
        f'simulate({{method=>"nf", gml=>1000000, t_end=>{t_next}, n_steps=>200, continue=>{cont}}})'
    )

with open("ctrl_4_pulses_with_SA.bngl", "w") as f:
    f.write(bngl_text + "\n" + "\n".join(actions))

# Run via PyBioNetGen
result = bngl.run("ctrl_4_pulses_with_SA.bngl", out="nfsim_out")
gdat = result["nfsim_driven"]

print(model.parameters)
