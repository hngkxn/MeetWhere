import geopandas as gpd

# Load data
gdf = gpd.read_file("data/RapidTransitSystemStation.shp")

print("Original CRS:", gdf.crs)

# Convert polygons → centroid (still SVY21)
gdf["centroid"] = gdf.geometry.centroid

# Switch active geometry to centroid
gdf = gdf.set_geometry("centroid")

# Convert SVY21 → WGS84 (lat/lon)
gdf = gdf.to_crs(epsg=4326)

# Extract coordinates
gdf["longitude"] = gdf.geometry.x
gdf["latitude"] = gdf.geometry.y

# Keep only useful fields
stations = gdf[["STN_NAM_DE", "latitude", "longitude"]]

stations.columns = ["station_name", "latitude", "longitude"]

print(stations.head())

# Save
stations.to_csv("data/mrt_stations.csv", index=False)

print("Saved mrt_stations.csv")