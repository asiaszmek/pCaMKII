import numpy as np
import matplotlib.pyplot as plt



    

if __name__ == "__main__":
    fname_ng = "CaMKII_holo_with_Ng.gdat"
    fname_no_ng = "CaMKII_holo.gdat"
    f_ng = open(fname_ng)
    f_no_ng = open(fname_no_ng)
    header_ng = f_ng.readline()[1:].lstrip().rstrip().split(" ")
    header_no_ng = f_no_ng.readline()[1:].lstrip().rstrip().split(" ")
    header_ng = [item for item in header_ng if item !=""]
    header_no_ng = [item for item in header_no_ng if item !=""]
    data_ng = np.loadtxt(f_ng)
    data_no_ng = np.loadtxt(f_no_ng)
    ng_idx = header_ng.index("pKCaM_tot")
    fig, ax = plt.subplots(1, 1)
    ax.plot(data_ng[:, 0], data_ng[:, ng_idx], label="+Ng")
    ax.plot(data_no_ng[:, 0], data_no_ng[:, ng_idx], label="-Ng")
    ax.legend()
    plt.show()
