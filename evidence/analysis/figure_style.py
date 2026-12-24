"""Shared publication typography for data-only figures; no data transformations."""
def apply_style(body_size=10, title_size=10):
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': body_size,
        'axes.labelsize': body_size, 'axes.titlesize': title_size,
        'axes.titleweight': 'bold', 'xtick.labelsize': body_size,
        'ytick.labelsize': body_size, 'legend.fontsize': body_size,
        'axes.spines.top': False, 'axes.spines.right': False,
        'axes.linewidth': .7, 'xtick.major.width': .7,
        'ytick.major.width': .7, 'pdf.fonttype': 42,
        'ps.fonttype': 42, 'svg.fonttype': 'none',
        'savefig.facecolor': 'white', 'hatch.linewidth': .65,
    })
