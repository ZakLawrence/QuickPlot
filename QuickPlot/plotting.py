import uproot
import numpy as np
import matplotlib.pyplot as plt
from .styles import get_cms_color


def load_hist(file, histname):
    """Load a ROOT histogram into (values, edges)."""
    with uproot.open(file) as f:
        h = f[histname]
        return h.to_numpy()
    

def get_sumw_from_runs(file):
    """Return genEventSumw total from the Runs tree."""
    with uproot.open(file) as f:
        if "Runs" not in f:
            raise RuntimeError(f"No 'Runs' tree in {file}")
        tree = f["Runs"]
        sumw = tree["genEventSumw"].array(library="np").sum()
    return float(sumw)

def apply_scaling(values, scale):
    return values * scale if scale is not None else values


def compute_scale(lumi=None, xsec=None, sumw=None, direct=None):
    if direct is not None:
        return direct
    if lumi is not None and xsec is not None and sumw is not None:
        return (lumi * xsec) / sumw
    return None


def plot_histograms(nominal, variations, output, xlabel="Observable", ylabel="Events", 
                    lumi=None, xsec=None, 
                    scale_nominal=None, scale_variations=None 
                    ):
    """
    Plot nominal + variations with ratio.

    Parameters
    ----------
    nominal : (filename, histname, label)
        The reference histogram.
    variations : list of (filename, histname, label)
        Histograms to compare against the nominal.
    output : str
        Path to save output file (.png/.pdf).
    xlabel, ylabel : str
        Axis labels.
    """
    # --- Load nominal
    sum_w =get_sumw_from_runs(n_file)
    n_file, n_name, n_label = nominal
    n_values, edges = load_hist(n_file, n_name)
    n_scale = compute_scale(lumi,xsec,sum_w,scale_nominal)
    n_values = apply_scaling(n_values,n_scale)

    # --- Load variations
    variations_loaded = []
    for f, h, l in variations:
        v_values, _ = load_hist(f, h)
        v_scale = None
        if scale_variations and i < len(scale_variations):
            v_scale = compute_scale(direct=scale_variations[i])
        elif lumi and xsec:
            v_scale = compute_scale(lumi,xsec,sum_w)
        v_values = apply_scaling(v_values,v_scale)
        variations_loaded.append((v_values, l))
        


    bin_centers = 0.5 * (edges[1:] + edges[:-1])

    # --- Plot
    fig, (ax, rax) = plt.subplots(
        2, 1, figsize=(8, 8), gridspec_kw={"height_ratios": [3, 1]}, sharex=True
    )

    # Main panel
    ax.step(bin_centers, n_values, where="mid", label=n_label, color="black", linewidth=2)
    for i, (v_values, v_label) in enumerate(variations_loaded):
        ax.step(bin_centers, v_values, where="mid", label=v_label, linestyle="--",color=get_cms_color(i))

    ax.set_ylabel(ylabel)
    ax.legend()
    ax.set_ylim(bottom=0)
    ax.tick_params(direction="in", top=True, right=True)

    # Ratio panel
    for i, (v_values, v_label) in enumerate(variations_loaded):
        ratio = np.divide(v_values, n_values, out=np.zeros_like(v_values, dtype=float), where=n_values != 0)
        rax.step(bin_centers, ratio, where="mid", label=v_label, color=get_cms_color(i))

    rax.axhline(1.0, color="black", linestyle="--", linewidth=1)
    rax.set_ylabel("Var/Nom")
    rax.set_xlabel(xlabel)
    rax.set_ylim(0.5, 1.5)
    rax.tick_params(direction="in", top=True, right=True)

    plt.tight_layout()
    plt.savefig(output)
    plt.close(fig)