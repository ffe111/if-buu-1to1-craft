<div align="center">

# 🏛️ IF-BUU 1:1 Craft

**Walk through a real 11-storey university building — block by block.**

A 1:1 scale Minecraft model of the Faculty of Informatics, Burapha University (BUU), Thailand,
generated entirely from Python, and built for **BUU Open House & Innovation Hub 2026**.

[English](README.md) | [ภาษาไทย](README.th.md)

[![Minecraft](https://img.shields.io/badge/Minecraft%20Java-1.21.11-4E9A06?style=for-the-badge&logo=minecraft&logoColor=white)](https://www.minecraft.net/)
[![PaperMC](https://img.shields.io/badge/Server-PaperMC-2B7DE9?style=for-the-badge)](https://papermc.io/)
[![BlueMap](https://img.shields.io/badge/3D%20Web%20Map-BlueMap-00B4D8?style=for-the-badge)](https://github.com/BlueMap-Minecraft/BlueMap)
[![Scale](https://img.shields.io/badge/Scale-1%20block%20%3D%201%20m-F59E0B?style=for-the-badge)](#-the-building-in-numbers)
[![Release](https://img.shields.io/badge/Release-v4.0.0-7C3AED?style=for-the-badge)](#-whats-new-in-v40)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)](LICENSE)

<br/>

<img src="docs/images/v4-model-ne.png" alt="Voxel render of the IF-BUU building v4.0 seen from the north-east" width="820"/>

*v4.0 rendered from the datapack's own block commands (offline review model, north-east view).*

</div>

---

## ✨ What you can do

* 🚶 **Walk in from the street**, up the front steps, under the curved canopy and into the lobby.
* 🛗 **Ride the lift** from the basement to 11F — no operator rights needed.
* 🚪 **Find 84 rooms** with their real room numbers: computer labs, lecture halls, the library, research labs and the 280-seat hall.
* 🔬 **Visit the 7th floor**: DMI Lab, FabLab / Vision Lab and Creative Co-Working.
* 🧊 **Spin the model in a browser**: download [`docs/model-review.html`](docs/model-review.html) and open it — no Minecraft, no server.
* 🗺️ **Explore it on the web** with BlueMap when you run the server.

## 🆕 What's new in v4.0

The building was **redrawn from scratch**, not patched.

| | v3.x | v4.0 |
| :--- | :--- | :--- |
| Footprint (E–W × N–S) | ~49 × 54 blocks, too deep | **51 × 36**, fitted to the column grid and satellite imagery |
| Floor plans | positioned by eye | 10 plan sheets rectified onto one metric grid (mean error 0.07–0.18 m) |
| Storey height | 5–7 blocks | about 4.35 m, rounded per floor |
| Orientation | interior turned 90° | plan top = north on every floor |
| Surroundings | approximate | one-way loop road, covered drop-off, motorcycle lots, Fueang Fa Road |
| In-server checks | 13 | **139 / 139 passed** (signs, lift landings, key blocks) |

## 🏢 Floor guide

| Floor | What is there |
| :---: | :--- |
| **B1** | Basement car park *(layout unknown, placeholder)* |
| **1F** | Activity hall, Student Union `IF-109`, control and utility rooms, covered drop-off |
| **2F** | Library, offices, dean and executive rooms, meeting room `IF-212`, covered terrace |
| **3F** | Computer labs `IF-3C01`–`3C04`, lecture hall `IF-3M210` |
| **4F** | Computer labs `IF-4C01`–`4C04`, server room, lecture hall `IF-4M210` |
| **5F** | Lecture rooms `IF-5T01`–`5T05`, two-storey hall `IF-5M210` |
| **6F** | Lecture rooms `IF-6T01`–`6T05` |
| **7F** | ★ DMI Lab, FabLab / Vision Lab, Creative Co-Working, `IF-7T01`, `IF-7T05` |
| **8F** | CIL, MCI, KST, MADI and ISERL labs, Eastern Software Park |
| **9F** | Lecturer offices |
| **10F** | Meeting rooms `IF-10M32`, `10M56`, `10M60` |
| **11F** | `IF-1109` and the 280-seat multipurpose hall `IF-11M280` |

## 📐 The building in numbers

| Item | Value | Confidence |
| :--- | :--- | :--- |
| Architect / completed | Architects 110, 2017 | Published |
| Location | `13.281348° N, 100.924111° E`, Chon Buri | Verified |
| Footprint | 51 × 36 m, three 9 m bays on the east side | Measured from plans and satellite |
| Storeys | 11 + basement | Published |
| Storey height | ~4.35 m | **Estimate** (±0.2 m) from drone footage |
| Floor area | 16,739 m² on 1F–11F (about 17,900 with B1) vs. 18,309 m² published | Close, not forced to match |
| World axes | `+X` east (Fueang Fa Road), `-Z` north, street surface `y = -1` | — |

Sources and confidence for each item: [source inventory](docs/05-source-inventory.th.md) *(Thai)*.

## 🛠️ Quick start

### Option A — datapack only (single player or your own server)

Tested on Java **1.21.11**. Use a **spare superflat world in Creative mode with cheats on**: the build overwrites blocks around you.

1. Copy `world/datapacks/if_buu_1to1/` into your world's `datapacks/` folder and run `/reload`.
2. Stand on flat ground where the building should go, then run:
   ```mcfunction
   /forceload add ~-60 ~-54 ~82 ~58
   /function if_buu:build_all
   ```

### Option B — full Open House server

Needs Python 3.10+ and Java 21 or newer.

```bash
git clone https://github.com/ffe111/if-buu-1to1-craft.git
cd if-buu-1to1-craft
python server/setup_server.py        # PaperMC, Geyser, Floodgate, ViaVersion, BlueMap, FAWE + datapack
```

Create `server/eula.txt` containing `eula=true` (after reading the [Minecraft EULA](https://www.minecraft.net/eula)), start `server/start_server.bat`, then type in the console:

```mcfunction
forceload add -64 -56 84 60
execute positioned 0 0 0 run function if_buu:build_all
setworldspawn 31 0 5
```

| Join from | Address |
| :--- | :--- |
| Java Edition 1.21.11 | `<server-ip>:25565` |
| Web browser (BlueMap) | `http://<server-ip>:8100` |
| Bedrock (phone / tablet) | `<server-ip>`, port `19132` — sign in with a Microsoft account; no Java account needed |

For BlueMap, set `accept-download: true` in `server/plugins/BlueMap/core.conf`, then run `bluemap reload`.

### 🛗 Lift commands

```mcfunction
/trigger if_floor set 7     # 1–11 = floor, 99 = basement
```

An operator can send everyone a clickable floor menu: `/execute as @a run function if_buu:elevator_menu`

## ⚙️ How it is built

```
fire-escape plans ─┐
satellite imagery ─┼─► rectify_plans.py ─► building.py ─► generate_datapack.py ─► Minecraft datapack
photos & 360° tour ┘                            │
                                                └─► preview_model.py ─► offline 3D review page
```

Every block comes from code, so a wrong wall is a one-line fix followed by a rebuild.

```text
├── scripts/
│   ├── building.py               # The building, drawn in metres on the column grid
│   ├── generate_datapack.py      # Site, campus, lift and datapack writer
│   ├── rectify_plans.py          # Warps plan photos onto the metric grid
│   ├── preview_model.py          # Builds docs/model-review.html
│   └── ...                       # Reference download / OSM helpers
├── world/datapacks/if_buu_1to1/  # Ready-to-use datapack
├── server/                       # Setup script, config example, automated test
├── docs/                         # Plan, block spec, floor directory, registration, sources
└── data/building_spec.json       # Machine-readable dimensions
```

Run the in-server test (starts and stops its own server, so stop yours first):

```bash
python server/test_server.py
```

## 🚧 Known limits

Help is welcome — each of these needs real-world information:

- [ ] **Basement:** no floor plan, and the car ramp is not modelled because its position is unknown.
- [ ] **9F:** room sizes come from a schematic, not a scaled plan.
- [ ] **DMI Lab room number:** placed in `IF-7T04` for now.
- [ ] **Storey heights:** waiting for as-built drawings or an on-site measurement.
- [ ] **West façade:** based on oblique satellite imagery only.
- [ ] **Real Bedrock devices:** joining and the lift are tested with a simulated client on the local machine; a phone or tablet with a Microsoft sign-in has not been tried yet.
- [ ] **Open House extras:** NPC guides and quiz stations.

## 🎉 BUU Open House & Innovation Hub 2026

> *"Informatics – A Place Fostering Your Creative Innovations"*

* 📅 **20–21 November 2026**, 09:00–16:30 (GMT+7)
* 📍 Thamrong Buasri Hall and the **7th floor of the Faculty of Informatics, BUU**
* 🔬 AI Vision in Action · Robot Arm Controls *(Vision Lab)* · AI/AR/VR Testing · Industry 5.0 Demo *(DMI Lab)*
* 🌐 [informatics.buu.ac.th](https://informatics.buu.ac.th)

## 🙏 Sources and credits

* [Architects 110 project page](https://www.architects110.com/project/lecture-center-administrative-office-faculty-informatics-burapha-university/) — design and photography
* [Informatics 360 VR Tour](https://www.informatics.buu.ac.th/?page_id=6718) and public faculty documents
* [Faculty video with drone footage](https://youtu.be/sZNbqHN57PM)
* Esri World Imagery (incl. Wayback) and Google Open Buildings
* [PaperMC](https://papermc.io/), [GeyserMC](https://geysermc.org/), [BlueMap](https://github.com/BlueMap-Minecraft/BlueMap), [FastAsyncWorldEdit](https://github.com/IntellectualSites/FastAsyncWorldEdit)

The MIT license covers this repository's code and model. Third-party photos and documents belong to their owners and are not redistributed here.

---

<div align="center">

⭐ **Like the idea of rebuilding your own campus in blocks? Star the repo and make it yours.**

</div>
