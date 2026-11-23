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

#df_plot = df1.iloc[::10].copy()

p = (
    ggplot(df1, aes(x="pos", xend="pos", color="genotype"))
    + geom_segment(
        aes(y=0, yend=1),
        size=0.5,
        alpha=0.4
    )
    + scale_color_manual(
        values={
            "0/0": "#E41A1C", #red - homozygous common
            "0/1": "#377EB8", #blue - heterozygous
            "1/1": "#4DAF4A" #green - homozygous rare
        }
    )
    + facet_grid("sample ~ chrom", scales="free_x")
    + theme(
        figure_size=(64, 64),
        aspect_ratio=0.6,
        subplots_adjust={
            "wspace": 0.15,
            "hspace": 0.25
        }
    )
)

p.save(
    snakemake.output[0],
    width=70,
    height=70,
    limitsize=False
)