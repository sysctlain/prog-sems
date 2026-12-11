import numpy as np
import pandas as pd
from pandas import Series, DataFrame
import matplotlib.pyplot as plt
import seaborn as sns

# Не нейрослопный opinionated модуль для лаб и визуализации
p = plt.rcParams
# p["figure.figsize"] = 6, 2.5
# p["figure.edgecolor"] = "black"
# p["figure.facecolor"] = "#f9f9f9"

# p["axes.linewidth"] = 1
# p["axes.facecolor"] = "#f9f9f9"
# p["axes.ymargin"] = 0.1
# p["axes.spines.bottom"] = True
# p["axes.spines.left"] = True
# p["axes.spines.right"] = False
# p["axes.spines.top"] = False
# p["text.usetex"] = True
# p["font.family"] = "CMU Serif"
# p["font.serif"] = ["CMU Serif"]
# p["mathtext.fontset"] = "cm"
# p["font.monospace"] = [""]

# p["axes.grid"] = False
# p["grid.color"] = "black"
# p["grid.linewidth"] = 0.1
# 
# p["xtick.bottom"] = True
# p["xtick.top"] = False
# p["xtick.direction"] = "out"
# p["xtick.major.size"] = 5
# p["xtick.major.width"] = 1
# p["xtick.minor.size"] = 3
# p["xtick.minor.width"] = 0.5
# p["xtick.minor.visible"] = True
# 
# p["ytick.left"] = True
# p["ytick.right"] = False
# p["ytick.direction"] = "out"
# p["ytick.major.size"] = 5
# p["ytick.major.width"] = 1
# p["ytick.minor.size"] = 3
# p["ytick.minor.width"] = 0.5
# p["ytick.minor.visible"] = True
# 
# p["lines.linewidth"] = 2
# p["lines.marker"] = "o"
# p["lines.markeredgewidth"] = 1.5
# p["lines.markeredgecolor"] = "auto"
# p["lines.markerfacecolor"] = "white"
# p["lines.markersize"] = 6


# def read_file_into_dataframe


#no xerr!!!
def plot_df(df: DataFrame, *args, **kwargs):
    if len(df.columns) == 4:
        xl, yl, dxl, dyl = df.columns
        dx = df[dxl]
        dy = df[dyl]
    elif len(df.columns) == 3:
        xl, yl, dyl = df.columns
        dx = np.zeros(df.size)
        dy = df[dyl]
    elif len(df.columns) == 2:
        xl, yl = df.columns
        dx = Series()
        dy = Series()
    else:
        raise Exception("Invalid DataFrame provided")

    plot2D(df[xl], df[yl], yerr=dy, title=f"{yl}({xl})", xlabel=xl, ylabel=yl, *args, **kwargs)

def plot_multiple(xs, ys, *args, **kwargs):
    fig, ax = plt.subplots(figsize=(8, 8))

    for i in len(xs):
        fig, ax = plot2D(xs[i], ys[i], ax=ax, fig=fig, *args, **kwargs)

    fig.show()


# no xerr!!!
def plot2D(x: Series, y: Series, errors=False, yerr=None, title="Крутой график", \
         xlabel=r"$X$", ylabel=r"$Y$", show_zero=False, linearize=True, major=True, minor=True, \
            savefig="no", ax=None, fig=None, limit=False):

    if (not ax) or (not fig):
        fig, ax = plt.subplots(figsize=(8, 8))

    ax.set_title(title)
    # plt.axis([0,0.25,0,1.3]) # масштабы осей

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    if minor:
        ax.minorticks_on()
        ax.grid(True, which="minor", linestyle=":")
    if major:
        ax.grid(True, which="major", linestyle="--")

    # TODO
    if show_zero:
        ax.set_xlim([0, x.max()*1.1])
        ax.set_ylim([0, y.max()*1.1])
    elif limit:
        ax.set_xlim([x.min() * 0.8, x.max() * 1.1])
        ax.set_ylim([y.min() * 0.8, y.max()*1.1])


    if errors:
        ax.errorbar(x, y, yerr, fmt='none')
    ax.scatter(x, y, color='black', zorder=3, label="Измерения")
    if linearize:
        xx = np.arange(0, ax.get_xlim()[1] + 0.5)
        if errors:
            #только yerr учитывается

            (k, b), cov = np.polyfit(x, y, deg=1, w=1/yerr, cov='unscaled')
            k_err, b_err = np.sqrt(np.diag(cov))

            ax.plot(xx, k * xx + b, label=("МНК:"
                "\n"
                rf"$k=({k:.2f}\pm{k_err:.2f})$"
                "\n"
                rf"$b=({b:.2f}\pm{b_err:.2f})$"), linestyle="--", zorder=2)
        else:
            k, b = np.polyfit(x, y, deg=1)
            ax.plot(xx, k * xx + b, label=f"МНК: k={k:.2f}, b={b:.2f}", linestyle="--", zorder=2)

    
    ax.legend()


    if savefig != "no":
        fig.savefig(savefig + ".pdf")


    # fig.show()

    return fig, ax

# histograms
# 2d
# 3d