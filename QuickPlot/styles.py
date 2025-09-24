import matplotlib.pyplot as plt 

def set_hep_style():
    """Set matplotlib defaults to a HEP-like style."""
    plt.rcParams.update({
        "font.size": 16,
        "axes.linewidth": 1.2,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "legend.frameon": False,
    })

CMS_COLORS=[
    '#3f90da',		
    '#ffa90e',		
    '#bd1f01',
    '#94a4a2',
    '#832db6',
    '#a96b59',
    '#e76300',
    '#b9ac70',
    '#717581',
    '#92dadd',
]

def get_cms_color(i):
    if i < len(CMS_COLORS):
        return CMS_COLORS[i]
    else:
        return plt.rcParams["axes.prop_cycle"].by_key()["color"][i % len(plt.rcParams["axes.prop_cycle"].by_key()["color"])]
