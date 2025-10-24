import glob
import os

import laspy
import shapely

from shapely import MultiPoint
import geopandas as gpd

dir_ = r"D:\Tests\Extents\Lines"
odir = r"D:\Tests\Extents\out"

def convert_to_convex_hull(file):

    ext = os.path.splitext(file)[1]
    if ext == ".laz" or ext == ".las":
        las_data = laspy.read(file)
        xy = las_data.xyz[:, 0:2]
    elif ext == ".e57":

    convex_hull = shapely.convex_hull(MultiPoint(xy))

    # Wrap in GeoDataFrame
    gdf = gpd.GeoDataFrame([{"geometry": convex_hull}], crs="EPSG:2154")  # adjust CRS as needed

    name = os.path.splitext(os.path.split(file)[-1])[0]
    out = os.path.join(odir, name + ".gpkg")  # Export for QGIS
    gdf.to_file(out, driver="GPKG")  # GeoPackage
    # Or as Shapefile
    # gdf.to_file("lidar_extent.shp")  # shapefile

    return name

#%%
files = glob.glob(os.path.join(dir_, "*.laz"))

#%%
las_data = laspy.read(files[1])

#%%
xy = las_data.xyz[:, 0:2]
convex_hull = shapely.convex_hull(MultiPoint(xy))

#%%
# Wrap in GeoDataFrame
gdf = gpd.GeoDataFrame([{"geometry": convex_hull}], crs="EPSG:2154")  # adjust CRS as needed

# Export for QGIS
out = os.path.join(odir, "lidar_extent.gpkg")
gdf.to_file(out , driver="GPKG")  # GeoPackage
# Or as Shapefile
#gdf.to_file("lidar_extent.shp")  # shapefile

#%%
ret = convert_to_convex_hull(files[0])

#%%
ret = convert_to_convex_hull(r"D:\Tests\Extents\Stations\10_mixed_2_single_3.e57")