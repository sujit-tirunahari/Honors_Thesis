#genotype plot only for muller D

import pandas as pd
from plotnine import (
    ggplot,
    aes,
    geom_segment,
    facet_grid,
    theme,
    scale_color_manual
)

df1 = pd.read_table(snakemake.input[0])

# Filter for Muller D only
df_plot = df1[df1["chrom"].str.contains("Muller_D")].copy()

p = (
    ggplot(df_plot, aes(x="pos", xend="pos", color="genotype"))
    + geom_segment(
        aes(y=0, yend=1),
        size=0.5,
        alpha=0.1
    )
    + scale_color_manual(
        values={
            "0/0": "#E41A1C",  # Red - homozygous common
            "0/1": "#377EB8",  # Blue - heterozygous
            "1/1": "#4DAF4A"   # Green - homozygous rare
        }
    )
    + facet_grid("sample ~ chrom", scales="free_x")
    + theme(
        figure_size=(32, 18),
        subplots_adjust={
            "left": 0.04,
            "right": 0.96,
            "top": 0.98,
            "bottom": 0.05,
            "hspace": 0.15,
            "wspace": 0.05
        }
    )
)

p.save(
    snakemake.output[0],
    width=32,
    height=18,
    dpi=300,
    limitsize=False
)