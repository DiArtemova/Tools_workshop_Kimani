#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install eurostat pandas')


# In[3]:


import eurostat
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from IPython.core.interactiveshell import InteractiveShell
InteractiveShell.ast_node_interactivity = "all"        # each cell shows the result of every expression in it, not only the last one
import warnings; warnings.filterwarnings("ignore")
print("Done")


# In[5]:


air = eurostat.get_data_df('ttr00011')
sea = eurostat.get_data_df('ttr00009')
roads = eurostat.get_data_df('ttr00005')
water = eurostat.get_data_df('ttr00007')
rail = eurostat.get_data_df('ttr00006')
gdp = eurostat.get_data_df('tec00114')


# In[6]:


air.head()
air.info()
sea.head()
sea.info()
roads.head()
roads.info()
water.head()
water.info()
rail.head()
rail.info()
gdp.head()
gdp.info()


# In[8]:


modes = ["air", "sea", "road", "rail", "water"]
cols = modes + ["gdp_pps_index"]

# 1. countries only, no aggregates
agg = ("EU27_2020", "EA", "EU", "EFTA")
d = data[~data["geo"].str.startswith(agg)].copy()

# 2. common period (choose the years you need)
y0, y1 = 2014, 2025
d = d[d["year"].between(y0, y1)]

# 3. keep countries with no missing value in any column and year
n_years = y1 - y0 + 1
counts = d.groupby("geo")[cols].count()
full = counts[(counts == n_years).all(axis=1)].index

d_full = d[d["geo"].isin(full)]
print(len(full), sorted(full))


# In[10]:


d_full.head(7)


# In[11]:


lost = counts.drop(index=full, errors="ignore")
lost[(lost < n_years)].dropna(how="all").head(20)   # shows where gaps are


# In[12]:


# trends: index each country to its first year = 100
base = d_full[d_full["year"] == y0].set_index("geo")[modes]
idx = d_full.set_index("geo")[["year"] + modes].copy()
for m in modes:
    idx[m] = idx[m] / base[m] * 100
idx.reset_index().groupby("year")[modes].median()   # median trend per mode

# transport vs GDP: within-country correlation of year-on-year changes
chg = d_full.sort_values(["geo", "year"]).groupby("geo")[cols].pct_change()
chg = chg.drop(columns="gdp_pps_index").join(
    d_full.set_index(d_full.index)["gdp_pps_index"].groupby(d_full["geo"]).diff().rename("gdp_diff"))
chg.corr()["gdp_diff"]


# In[13]:


import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

os.makedirs("figures", exist_ok=True)
sns.set_theme(style="whitegrid", context="notebook")
modes = ["air", "sea", "road", "rail", "water"]


# In[14]:


# Trend per mode (index, first year = 100)

y0 = d_full["year"].min()
base = d_full[d_full["year"] == y0].set_index("geo")[modes]
idx = d_full.set_index("geo")[["year"] + modes].copy()
idx[modes] = idx[modes] / base.reindex(idx.index)[modes].values * 100
idx = idx.reset_index().melt(id_vars=["geo", "year"], var_name="mode", value_name="index")

fig, ax = plt.subplots(figsize=(9, 5))
sns.lineplot(data=idx, x="year", y="index", hue="mode",
             estimator="median", errorbar=("pi", 50), ax=ax)
ax.axhline(100, color="grey", ls="--", lw=1)
ax.set(title=f"Freight transport by mode, median across countries ({y0} = 100)",
       xlabel="", ylabel="Index")
fig.tight_layout(); fig.savefig("figures/trend_modes.png", dpi=200)


# In[15]:


# Country trends, one panel per mode

g = sns.relplot(data=idx, x="year", y="index", hue="geo", col="mode",
                col_wrap=3, kind="line", height=3, legend=False,
                facet_kws={"sharey": False})
g.set_titles("{col_name}")
g.figure.suptitle("Index by country and mode", y=1.02)
g.savefig("figures/trend_countries.png", dpi=200)


# In[16]:


# Transport versus GDP (latest year)

latest = d_full[d_full["year"] == d_full["year"].max()]
fig, axes = plt.subplots(1, len(modes), figsize=(18, 3.6), sharey=True)
for ax, m in zip(axes, modes):
    sns.regplot(data=latest, x="gdp_pps_index", y=m, ax=ax,
                scatter_kws={"s": 25}, line_kws={"lw": 1})
    ax.set_yscale("log")
    ax.set(title=m, xlabel="GDP per capita (EU = 100)", ylabel="")
    for _, r in latest.iterrows():
        ax.annotate(r["geo"], (r["gdp_pps_index"], r[m]), fontsize=6)
axes[0].set_ylabel("Thousand tonnes (log)")
fig.tight_layout(); fig.savefig("figures/transport_vs_gdp.png", dpi=200)


# In[17]:


# Correlation heatmap (year-on-year changes)

chg = (d_full.sort_values(["geo", "year"])
       .groupby("geo")[modes + ["gdp_pps_index"]].pct_change()
       .dropna())
fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(chg.corr(), annot=True, fmt=".2f", cmap="RdBu_r", center=0, ax=ax)
ax.set_title("Correlation of yearly changes")
fig.tight_layout(); fig.savefig("figures/corr_changes.png", dpi=200)


# In[ ]:




