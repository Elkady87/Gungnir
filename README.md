# GUNGNIR V1.0 - Street-Level Geospatial Reconnaissance

**Gungnir** (the spear of Odin that never misses) is a high-precision IP
intelligence and geolocation framework. Unlike standard trackers that
often get anchored to ISP central gateways, Gungnir uses a
**Multi-Heuristic Street-Vec Engine** to decouple targets from network
hubs and map them to residential sectors.

------------------------------------------------------------------------

## 🛠 Features

-   **Hub Anchor Bypass:** Advanced logic to detect and bypass common
    ISP "Gateway Walls" (e.g., Cairo Central Hubs).
-   **Street-Vec Triangulation:** Uses a 25-point Gaussian probability
    mesh to pinpoint residential street clusters.
-   **Sub-Sector Partitioning:** Specifically optimized for high-density
    and suburban regions (Al Shorouk, Mokattam, and Texas-Border Mesh).
-   **Infrastructure Aware:** Detects specific ISP backbones (Etisalat,
    TE-Data, etc.) to apply custom coordinate drift vectors.
-   **Persistent Research Session:** Built for continuous intelligence
    gathering without tool restarts.
-   **Auto-Export:** All successful locks are timestamped and exported
    to `Gungnir_Logs.txt`.

------------------------------------------------------------------------

## 📂 Project Structure

``` text
Gungnir/
├── core/
│   ├── __init__.py      # Package initialization (Required for imports)
│   └── engine.py        # The Street-Vec Math Engine
├── main.py              # User CLI & Intelligence Controller
├── Gungnir_Logs.txt     # Local Database for acquired locks
└── requirements.txt     # System dependencies
```

------------------------------------------------------------------------

## 🚀 Installation & Usage

Clone the repository:

``` bash
git clone https://github.com/Elkady87/Gungnir.git
cd Gungnir
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

**Configure API Key**:
* Open `main.py` in a text editor.
* Locate the line: `IPINFO_TOKEN = 'YOUR_API_KEY_HERE'`.
* Replace `'YOUR_API_KEY_HERE'` with your personal token from [IPinfo.io](https://ipinfo.io/).

Launch Gungnir:

``` bash
python main.py
```

------------------------------------------------------------------------

## 🧠 Methodology: The Street-Vec Logic

Standard geolocation tools often provide coordinates for the ISP's
physical server building, not the user. Gungnir solves this by applying
Inverse Decic Weighting ($1/dist^{10}$).

By generating a 25-point probability cloud around the detected network
edge and weighting those points at the 10th power, the engine "snaps"
the pin to the most likely residential street block, effectively
filtering out the ISP's central routing data.

------------------------------------------------------------------------

## 👤 Author

Elkady87 - Cybersecurity Researcher & Lead Developer\
GitHub: https://github.com/Elkady87

------------------------------------------------------------------------

## 🛡️ Acknowledgments
* Data provided by **IPinfo.io** — used for initial backbone identification and gateway mapping during the development of the Street-Vec algorithm.

## ⚠️ Disclaimer

Gungnir is a tool designed for digital forensics, network research, and
academic cybersecurity studies. Always ensure you have permission before
targeting third-party infrastructure.
