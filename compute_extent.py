import glob
import os

import laspy
import numpy as np
from shapely.geometry import MultiPoint
import geopandas as gpd

dir_ = r"D:\Tests\Extents\Lines"

#%% 1️⃣ Collect all points
xs, ys = [], []
for f in glob.glob(os.path.join(dir_, "*.laz")):
    with laspy.open(f) as fh:
        header = fh.header
        x = fh.X * header.scale[0] + header.offset[0]
        y = fh.Y * header.scale[1] + header.offset[1]
        xs.append(x)
        ys.append(y)

x_all = np.hstack(xs)
y_all = np.hstack(ys)

#%% 2️⃣ Compute convex hull
points = np.column_stack((x_all, y_all))
convex_hull = MultiPoint(points).convex_hull

#%% 3️⃣ Save as GeoPackage (or Shapefile)
gdf = gpd.GeoDataFrame([{"geometry": convex_hull}], crs="EPSG:2154")
gdf.to_file("lidar_extent.gpkg", driver="GPKG")
