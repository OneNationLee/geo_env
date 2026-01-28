import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pdb
import xarray as xr
# open the nc file as a dataset
dset = xr.open_dataset(r'../Data/N21E039.SRTMGL1_NC.nc')
# set the breakpoint 1
pdb.set_trace()
# load the dem data
DEM = np.array(dset.variables['SRTMGL1_DEM'])
# close the dataset
dset.close()
# set the breakpoint 2
pdb.set_trace()
# plot the dem data
plt.imshow(DEM)
# set the colorbar
cbar = plt.colorbar()
# set the label of colorbar
cbar.set_label('Elevation (m asl)')
# save the figure
plt.savefig('assignment_1.png',dpi=300)
