<div align="center">
  <a href="https://www.informatics.buu.ac.th/?page_id=133">
    <img src="docs/images/buu-informatics-logo.png" alt="Burapha University and Faculty of Informatics logos" width="170">
  </a>
  <h1>IF-BUU 1:1 Craft</h1>
  <p>A Minecraft recreation of the Faculty of Informatics, Burapha University<br>Bang Saen, Chon Buri, Thailand</p>
  <p><a href="README.th.md">ภาษาไทย</a> · <a href="#explore-in-3d">Explore in 3D</a> · <a href="#windows-setup-from-scratch">Windows setup</a> · <a href="#floor-guide">Floor guide</a></p>
  <img src="docs/images/readme-campus.png" alt="Northeast view of the Minecraft model showing the tower, curved entrance canopy, and Fueang Fa Road" width="960">
  <p><strong>1 block ≈ 1 metre</strong> &nbsp;·&nbsp; <strong>51 × 36 m footprint</strong> &nbsp;·&nbsp; <strong>11 floors + basement</strong> &nbsp;·&nbsp; <strong>84 rooms</strong></p>
</div>

## Explore in 3D

[Download the project ZIP](https://github.com/ffe111/if-buu-1to1-craft/archive/refs/heads/main.zip), extract it, and open [docs/model-review.html](docs/model-review.html) from the extracted folder in your browser. Drag to orbit, scroll to zoom, or select a floor to look inside. It works offline with just a browser.

| What you want to do | Start here |
| --- | --- |
| Walk through the building on your own | [Java Edition single-player](#java-edition-single-player) |
| Host a tour for Java and Bedrock players on your network | [Windows setup from scratch](#windows-setup-from-scratch) |
| Compare the model with the real building | [Architects 110 project photos](https://www.architects110.com/project/lecture-center-administrative-office-faculty-informatics-burapha-university/) · [Faculty 360° tour](https://www.informatics.buu.ac.th/?page_id=6718) · [Faculty drone footage](https://youtu.be/sZNbqHN57PM?t=9) · [Campus location](https://www.google.com/maps/search/?api=1&query=13.281348%2C100.924111) |

## Windows setup from scratch

Use Windows 10 or 11, an internet connection for the first run, and a few GB of free disk space. The launcher allows the server to use up to 4 GB of RAM. If you also run the game on the same PC, leave enough RAM for both. The ZIP path needs no Git. Install [Minecraft](https://www.minecraft.net/en-us/download) separately on the device you'll play on. Browser visitors can use BlueMap without installing the game.

### 1. Install Python and Java

Open **PowerShell** from Start and run these commands one at a time. [WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/) may ask you to accept terms or approve an installer prompt.

~~~powershell
winget install --exact --id Python.Python.3.14 --source winget
winget install --exact --id Microsoft.OpenJDK.21 --source winget
~~~

If WinGet is unavailable, use the [Python 3.14 Windows installer](https://www.python.org/downloads/windows/) and the [OpenJDK 21 MSI](https://learn.microsoft.com/en-us/java/openjdk/download#openjdk-21). In the Python installer select **Add Python to PATH**, and keep the option to install the Python launcher. In the Java installer enable the **PATH** option if prompted.

Close PowerShell, open it again, and verify both commands. The setup script works with Python 3.10 or later. Use [Java 21](https://docs.papermc.io/paper/getting-started/#requirements) for Paper 1.21.11.

~~~powershell
py -3 --version
java -version
~~~

### 2. Download and prepare the server

1. On GitHub, choose **Code → Download ZIP** from the [main branch](https://github.com/ffe111/if-buu-1to1-craft/tree/main). The current branch includes the Bedrock setup added after the v4.0.0 tag.
2. In File Explorer, right-click the ZIP and select **Extract All**. Open the extracted folder containing **README.md**, **server**, and **world**.
3. Click the File Explorer address bar, type **powershell**, and press **Enter**. In the PowerShell window that opens, run the command below.

~~~powershell
py -3 .\server\setup_server.py
~~~

Wait for **Setup complete!**. The script downloads Paper, Geyser, Floodgate, ViaVersion, BlueMap, and FastAsyncWorldEdit, then copies the included datapack into the server world folder.

### 3. Accept the EULA and start Paper

Read the [Minecraft EULA](https://www.minecraft.net/eula). If you agree, run these commands in the same PowerShell window. Leave the server window open and wait for **Done (…)! For help, type "help"**. Startup can take a few minutes while Paper downloads files and Geyser connects to its network services.

~~~powershell
Set-Content -LiteralPath .\server\eula.txt -Value 'eula=true' -Encoding ascii
.\server\start_server.bat
~~~

### 4. Build the campus once

In the **Paper server console**, enter the following lines one at a time without a leading slash. After `forceload add`, wait a few seconds for the chunks to load. The build writes over the site, so use the fresh flat world created by this guide.

~~~mcfunction
forceload add -64 -56 84 60
execute positioned 0 0 0 run function if_buu:build_all
setworldspawn 31 0 5
save-all
~~~

Players spawn by the entrance. For later sessions, open **server/start_server.bat** and keep the console open. To shut down and save, type `stop` in the server console.

### 5. Join the tour

| From | On the server PC | From another device on the same network |
| --- | --- | --- |
| **Java Edition 1.21.11** | server address `localhost:25565` | server IPv4 address with port `25565` (TCP) |
| **Bedrock Edition** | `127.0.0.1`, port `19132` if playing on the host | server IPv4 address, port `19132` (TCP and UDP) |
| **BlueMap in a browser** | [http://localhost:8100](http://localhost:8100) after enabling BlueMap | HTTP on the server IPv4 address, port `8100` (TCP) |

- **Java Edition.** In Minecraft Launcher, open **Minecraft: Java Edition → Installations → New installation**, pick **release 1.21.11**, and launch it. In the game, use **Multiplayer → Direct Connection**. See the [official version guide](https://help.minecraft.net/hc/en-us/articles/360034754852-Changing-game-versions-).
- **Bedrock.** Sign in with the Microsoft account you use for Bedrock, then choose **Play → Servers → Add Server**. Floodgate handles sign-in for Bedrock players. Check your build against [Geyser's supported versions](https://geysermc.org/wiki/geyser/supported-versions/). A simulated client joined and used the lift over RakNet. NetherNet has been checked at startup. A physical phone or tablet still needs an end-to-end test.
- **BlueMap.** After the first launch, open **server/plugins/BlueMap/core.conf**, read the comments, and change **accept-download: false** to **accept-download: true**. Save, type `bluemap reload` in the Paper console, and wait for the first render. See the [BlueMap installation guide](https://bluemap.bluecolored.de/wiki/getting-started/Installation.html).

For a device on the same network, run `ipconfig` in a separate PowerShell window on the server PC. Use the **IPv4 Address** of the active Wi-Fi or Ethernet adapter. If Windows Firewall prompts, allow Java on your trusted **Private** network.

<details>
<summary>Fix common setup problems</summary>

| Symptom | What to check |
| --- | --- |
| `py` or `java` is missing | Reopen PowerShell after installing. If you installed Python with PATH but without the launcher, use `python --version` and `python .\server\setup_server.py`. |
| `can't open file` or `paper.jar was not found` | Open PowerShell in the extracted project folder, then run step 2 and wait for **Setup complete!**. |
| Startup stops at Geyser for several minutes | Check `server/logs/latest.log` and the server PC's internet connection. See the [Geyser setup guide](https://geysermc.org/wiki/geyser/setup/?host=self&platform=paper). |
| EULA error | Check that **server/eula.txt** contains `eula=true`. The PowerShell command in step 3 writes the correct filename. |
| `Unknown function if_buu:build_all` | Type `datapack list enabled` in the server console and look for `file/if_buu_1to1`. If missing on this fresh setup, stop the server and rerun step 2. |
| Another device cannot connect | Keep the console open, use the host's current IPv4 address, and check that both devices share a LAN. For Bedrock, check both TCP and UDP on port 19132. See the [Geyser connection guide](https://geysermc.org/wiki/geyser/setup/?host=self&platform=paper). |
| BlueMap opens before the building appears | Confirm **accept-download: true**, run `bluemap reload`, and give the renderer time. Refresh the page afterward. |

</details>

## Java Edition single-player

1. Create a **new** Java 1.21.11 **Creative** world with commands enabled and **Generate Structures** off. Choose **World → Superflat → Customize → Presets**, paste this preset, and apply it.

   ~~~text
   minecraft:bedrock,58*minecraft:stone,4*minecraft:dirt,minecraft:grass_block;minecraft:plains
   ~~~

2. After creating the world, return to the title menu. In the world list choose **Edit → Open World Folder**. Copy the whole [if_buu_1to1](world/datapacks/if_buu_1to1) folder from the download into that world's **datapacks** folder. Inside **datapacks/if_buu_1to1**, you should see **pack.mcmeta** and **data**.
3. Reopen the world and enter these commands in **game chat**. Wait a few seconds after the third command. Use this only in the new world because the build replaces blocks.

   ~~~mcfunction
   /reload
   /tp @s 31 0 5
   /forceload add -64 -56 84 60
   /execute positioned 0 0 0 run function if_buu:build_all
   ~~~

## Floor guide

![Cutaway render of level 7 showing the classrooms, lift lobby and labs](docs/images/readme-floor-07.png)

*Level 7 cutaway rendered from the same blocks used in the game.*

In game chat, type `/trigger if_floor set 7` to visit level 7. Use **1–11** for the above-ground floors or **99** for B1. On a server, an operator can send a clickable menu by running `execute as @a run function if_buu:elevator_menu` in the console.

| Levels | Places to visit |
| --- | --- |
| B1 | Basement parking area |
| 1–2 | Entrance canopy, activity hall, Student Union, library and offices |
| 3–6 | Computer labs, classrooms and lecture halls |
| 7 | DMI Lab, FabLab / Vision Lab and Creative Co-Working |
| 8–9 | Research labs, Eastern Software Park and lecturers' offices |
| 10–11 | Meeting rooms and the 280-seat multipurpose hall |

[Room-by-room directory](docs/03-floor-directory.md) · [Plan measurements and how they were aligned](docs/04-plan-registration.th.md)

## About the model

The model was built for **BUU Open House & Innovation Hub 2026**. Version 4 uses a 51 × 36 m footprint based on the column grid and satellite imagery. The typical storey height of about 4.35 m is an estimate. B1 has a placeholder layout, floor 9 follows a schematic, and DMI Lab is placed in IF-7T04 pending confirmation of its room number.

- [Architecture and block specification](docs/02-architectural-spec.md)
- [Source inventory and measurement confidence](docs/05-source-inventory.th.md)
- [Python building model](scripts/building.py), [datapack generator](scripts/generate_datapack.py), and [server maintenance notes](server/README.md)

The exterior and cutaway above are renders of the project's generated blocks. Burapha University and Faculty of Informatics branding comes from the [faculty's official marks page](https://www.informatics.buu.ac.th/?page_id=133). See [BUU's usage guidance](https://www.buu.ac.th/en/buuasset/). The [MIT license](LICENSE) covers the project code and model. The faculty and university retain rights to their branding.
