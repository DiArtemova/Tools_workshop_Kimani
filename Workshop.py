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


# In[4]:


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

#hello 
