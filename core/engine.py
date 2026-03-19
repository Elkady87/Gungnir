import numpy as np

class GungnirEngine:
    def __init__(self):
        self.version = "1.0.0"
        self.author = "Elkady87"

    def calculate_precision_lock(self, nodes):
        try:
            lats = np.array([n['lat'] for n in nodes])
            lons = np.array([n['lon'] for n in nodes])
            weights = np.array([1 / (n['dist']**10) for n in nodes])
            f_lat = np.average(lats, weights=weights)
            f_lon = np.average(lons, weights=weights)
            return round(f_lat, 6), round(f_lon, 6)
        except:
            return None