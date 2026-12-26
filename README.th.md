<div align="center">
  <a href="https://www.informatics.buu.ac.th/?page_id=133">
    <img src="docs/images/buu-informatics-logo.png" alt="ตราสัญลักษณ์มหาวิทยาลัยบูรพาและคณะวิทยาการสารสนเทศ" width="170">
  </a>
  <h1>IF-BUU 1:1 Craft</h1>
  <p>อาคารคณะวิทยาการสารสนเทศ มหาวิทยาลัยบูรพา ใน Minecraft<br>บางแสน จังหวัดชลบุรี</p>
  <p><a href="README.md">English</a> · <a href="#ดูโมเดล-3-มิติ">ดูโมเดล 3 มิติ</a> · <a href="#ติดตั้งบน-windows-ตั้งแต่ต้น">วิธีติดตั้งบน Windows</a> · <a href="#เที่ยวแต่ละชั้น">เที่ยวแต่ละชั้น</a></p>
  <img src="docs/images/readme-campus.png" alt="โมเดล Minecraft มุมตะวันออกเฉียงเหนือ เห็นหอสูง หลังคาโค้งทางเข้า และถนนเฟื้องฟ้า" width="960">
  <p><strong>1 บล็อก ≈ 1 เมตร</strong> &nbsp;·&nbsp; <strong>ฐาน 51 × 36 ม.</strong> &nbsp;·&nbsp; <strong>11 ชั้นและชั้นใต้ดิน</strong> &nbsp;·&nbsp; <strong>84 ห้อง</strong></p>
</div>

## ดูโมเดล 3 มิติ

[ดาวน์โหลดโปรเจกต์เป็น ZIP](https://github.com/ffe111/if-buu-1to1-craft/archive/refs/heads/main.zip) แล้วแตกไฟล์ เปิด [docs/model-review.html](docs/model-review.html) จากโฟลเดอร์ที่แตกไว้ด้วยเบราว์เซอร์ ลากเพื่อหมุน เลื่อนล้อเพื่อซูม หรือเลือกชั้นเพื่อดูผังด้านใน เปิดแบบออฟไลน์ได้ด้วยเบราว์เซอร์อย่างเดียว

| อยากทำอะไร | เริ่มตรงนี้ |
| --- | --- |
| เดินสำรวจอาคารคนเดียว | [เล่นคนเดียวบน Java Edition](#เล่นคนเดียวบน-java-edition) |
| เปิดโลกให้เพื่อนเล่นบน Java และ Bedrock ในเครือข่ายเดียวกัน | [ติดตั้งบน Windows ตั้งแต่ต้น](#ติดตั้งบน-windows-ตั้งแต่ต้น) |
| เทียบโมเดลกับอาคารจริง | [ภาพอาคารจาก Architects 110](https://www.architects110.com/project/lecture-center-administrative-office-faculty-informatics-burapha-university/) · [ชมอาคารจริงแบบ 360°](https://www.informatics.buu.ac.th/?page_id=6718) · [ภาพโดรนของคณะ](https://youtu.be/sZNbqHN57PM?t=9) · [พิกัดบนแผนที่](https://www.google.com/maps/search/?api=1&query=13.281348%2C100.924111) |

## ติดตั้งบน Windows ตั้งแต่ต้น

ใช้ Windows 10 หรือ 11 มีอินเทอร์เน็ตสำหรับการรันครั้งแรก และพื้นที่ว่างบนดิสก์อย่างน้อยสองสาม GB ตัวเปิดเซิร์ฟเวอร์ให้ Java ใช้ RAM ได้สูงสุด 4 GB ถ้าเปิดเกมบนเครื่องเดียวกันให้เผื่อ RAM สำหรับเกมด้วย วิธีดาวน์โหลด ZIP ใช้ได้โดยไม่ต้องลง Git ส่วนเครื่องที่จะเข้าเล่นให้ติดตั้ง [Minecraft](https://www.minecraft.net/en-us/download) แยก ผู้เข้าชมผ่าน BlueMap ใช้แค่เว็บเบราว์เซอร์ได้

### 1. ลง Python และ Java

เปิด **PowerShell** จากเมนู Start แล้วรันทีละบรรทัด [WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/) อาจขอให้ยอมรับเงื่อนไขหรือยืนยันการติดตั้ง

~~~powershell
winget install --exact --id Python.Python.3.14 --source winget
winget install --exact --id Microsoft.OpenJDK.21 --source winget
~~~

ถ้าใช้ WinGet ไม่ได้ ให้ดาวน์โหลด [ตัวติดตั้ง Python 3.14 สำหรับ Windows](https://www.python.org/downloads/windows/) และ [ตัวติดตั้ง OpenJDK 21 แบบ MSI](https://learn.microsoft.com/en-us/java/openjdk/download#openjdk-21) ตอนลง Python ให้เลือก **Add Python to PATH** และคงตัวเลือกติดตั้ง Python Launcher ไว้ หากตัวติดตั้ง Java มีตัวเลือก **PATH** ให้เปิดใช้งานด้วย

ปิด PowerShell แล้วเปิดใหม่ จากนั้นตรวจให้ทั้งสองคำสั่งแสดงเวอร์ชัน สคริปต์ใช้ Python 3.10 ขึ้นไป คู่มือนี้ใช้ [Java 21](https://docs.papermc.io/paper/getting-started/#requirements) สำหรับ Paper 1.21.11

~~~powershell
py -3 --version
java -version
~~~

### 2. ดาวน์โหลดและเตรียมเซิร์ฟเวอร์

1. ที่ GitHub กด **Code → Download ZIP** จาก [สาขา main](https://github.com/ffe111/if-buu-1to1-craft/tree/main) ซึ่งมีการตั้งค่า Bedrock ที่เพิ่มหลัง tag v4.0.0
2. ใน File Explorer ให้คลิกขวาที่ ZIP แล้วเลือก **Extract All** เปิดโฟลเดอร์ที่แตกออกมาจนเห็น **README.md**, **server** และ **world**
3. คลิกแถบที่อยู่ของ File Explorer พิมพ์ **powershell** แล้วกด **Enter** จากนั้นรันคำสั่งด้านล่างในหน้าต่าง PowerShell ที่เปิดขึ้นมา

~~~powershell
py -3 .\server\setup_server.py
~~~

รอจนขึ้น **Setup complete!** สคริปต์จะดาวน์โหลด Paper, Geyser, Floodgate, ViaVersion, BlueMap และ FastAsyncWorldEdit แล้วคัดลอก datapack ของโครงการเข้าโฟลเดอร์โลก

### 3. อ่าน EULA แล้วเปิด Paper

อ่าน [Minecraft EULA](https://www.minecraft.net/eula) หากยอมรับเงื่อนไข ให้รันสองบรรทัดนี้ใน PowerShell หน้าต่างเดิม เปิดหน้าต่างเซิร์ฟเวอร์ไว้แล้วรอจนขึ้น **Done (…)! For help, type "help"** การเริ่มต้นอาจใช้เวลาสองสามนาทีระหว่าง Paper ดาวน์โหลดไฟล์และ Geyser เชื่อมต่อบริการเครือข่าย

~~~powershell
Set-Content -LiteralPath .\server\eula.txt -Value 'eula=true' -Encoding ascii
.\server\start_server.bat
~~~

### 4. สร้างอาคารครั้งแรก

พิมพ์คำสั่งต่อไปนี้ทีละบรรทัดใน **หน้าต่างเซิร์ฟเวอร์ Paper** โดยไม่ต้องใส่ `/` หน้าคำสั่ง หลัง `forceload add` ให้รอสักครู่ให้เกมโหลดพื้นที่ก่อน คำสั่งสร้างจะเขียนทับบล็อกในบริเวณอาคาร ให้ใช้กับโลกพื้นราบใหม่ที่สร้างตามคู่มือนี้

~~~mcfunction
forceload add -64 -56 84 60
execute positioned 0 0 0 run function if_buu:build_all
setworldspawn 31 0 5
save-all
~~~

ผู้เล่นจะเกิดใกล้ทางเข้า รอบถัดไปเปิด **server/start_server.bat** ได้เลย เมื่อเลิกเล่นให้พิมพ์ `stop` ในหน้าต่างเซิร์ฟเวอร์เพื่อบันทึกโลกและปิดเซิร์ฟเวอร์

### 5. เข้าเดินชม

| ช่องทาง | เข้าเครื่องเดียวกับเซิร์ฟเวอร์ | เข้าจากเครื่องอื่นในเครือข่ายเดียวกัน |
| --- | --- | --- |
| **Java Edition 1.21.11** | ที่อยู่ `localhost:25565` | IPv4 ของเครื่องเซิร์ฟเวอร์ พอร์ต `25565` (TCP) |
| **Bedrock Edition** | `127.0.0.1` พอร์ต `19132` หากเล่นบนเครื่องเซิร์ฟเวอร์ | IPv4 ของเครื่องเซิร์ฟเวอร์ พอร์ต `19132` (TCP และ UDP) |
| **BlueMap ผ่านเบราว์เซอร์** | [http://localhost:8100](http://localhost:8100) หลังเปิด BlueMap | ใช้ HTTP ไปยัง IPv4 ของเครื่องเซิร์ฟเวอร์ พอร์ต `8100` (TCP) |

- **Java Edition** ใน Minecraft Launcher เลือก **Minecraft: Java Edition → Installations → New installation** เลือกรุ่น **release 1.21.11** แล้วเข้าเกมผ่าน **Multiplayer → Direct Connection** ดู [คู่มือเลือกรุ่นของ Minecraft](https://help.minecraft.net/hc/en-us/articles/360034754852-Changing-game-versions-)
- **Bedrock** เข้าสู่ระบบด้วยบัญชี Microsoft ที่ใช้เล่น Bedrock แล้วเลือก **Play → Servers → Add Server** เซิร์ฟเวอร์ใช้ Floodgate รับบัญชี Bedrock ตรวจรุ่นเกมได้จาก [รายการรุ่นที่ Geyser รองรับ](https://geysermc.org/wiki/geyser/supported-versions/) ตัวเล่นจำลองเคยเข้าโลกและใช้ลิฟต์ผ่าน RakNet แล้ว ส่วน NetherNet ตรวจแล้วว่าเปิดรับการเชื่อมต่อ ยังรอทดสอบเข้าเล่นจากมือถือหรือแท็บเล็ตจริง
- **BlueMap** หลังเปิดเซิร์ฟเวอร์ครั้งแรก ให้เปิด **server/plugins/BlueMap/core.conf** อ่านคำอธิบายในไฟล์ แล้วเปลี่ยน **accept-download: false** เป็น **accept-download: true** บันทึกไฟล์ พิมพ์ `bluemap reload` ในหน้าต่างเซิร์ฟเวอร์ แล้วรอให้เรนเดอร์แผนที่ ดู [คู่มือติดตั้ง BlueMap](https://bluemap.bluecolored.de/wiki/getting-started/Installation.html)

ถ้าเข้าจากอีกเครื่องในเครือข่ายเดียวกัน ให้เปิด PowerShell อีกหน้าต่างบนเครื่องเซิร์ฟเวอร์แล้วรัน `ipconfig` ใช้ค่า **IPv4 Address** ของ Wi-Fi หรือ Ethernet ที่เชื่อมต่ออยู่ หาก Windows Firewall ถามสิทธิ์ ให้อนุญาต Java บนเครือข่าย **Private** ที่คุณไว้ใจ

<details>
<summary>แก้ปัญหาที่พบบ่อย</summary>

| อาการ | วิธีตรวจ |
| --- | --- |
| PowerShell หา `py` หรือ `java` ไม่เจอ | ปิดแล้วเปิด PowerShell ใหม่หลังติดตั้ง ถ้าลง Python แบบมี PATH แต่ไม่มี Launcher ให้ใช้ `python --version` และ `python .\server\setup_server.py` |
| ขึ้น `can't open file` หรือ `paper.jar was not found` | เปิด PowerShell จากโฟลเดอร์ที่แตกไฟล์แล้ว รันขั้นที่ 2 และรอจนเห็น **Setup complete!** |
| ค้างที่ Geyser หลายนาที | ตรวจ `server/logs/latest.log` และการเชื่อมต่ออินเทอร์เน็ตของเครื่องเซิร์ฟเวอร์ ดู [คู่มือตั้งค่า Geyser](https://geysermc.org/wiki/geyser/setup/?host=self&platform=paper) |
| เซิร์ฟเวอร์แจ้งเรื่อง EULA | ตรวจว่า **server/eula.txt** มี `eula=true` คำสั่งในขั้นที่ 3 จะสร้างไฟล์ชื่อที่ถูกต้อง |
| ขึ้น `Unknown function if_buu:build_all` | พิมพ์ `datapack list enabled` ในหน้าต่างเซิร์ฟเวอร์ แล้วตรวจว่ามี `file/if_buu_1to1` หากติดตั้งใหม่และยังไม่มี ให้ปิดเซิร์ฟเวอร์แล้วรันขั้นที่ 2 อีกครั้ง |
| เครื่องอื่นเข้าไม่ได้ | เปิดหน้าต่างเซิร์ฟเวอร์ไว้ ใช้ IPv4 ล่าสุดของเครื่องเซิร์ฟเวอร์ และเช็กว่าอยู่ใน LAN เดียวกัน สำหรับ Bedrock ให้เช็กพอร์ต 19132 ทั้ง TCP และ UDP ดู [คู่มือเชื่อมต่อของ Geyser](https://geysermc.org/wiki/geyser/setup/?host=self&platform=paper) |
| เปิด BlueMap ได้แต่ยังไม่เห็นอาคาร | ตรวจ **accept-download: true** พิมพ์ `bluemap reload` รอให้เรนเดอร์ แล้วรีเฟรชหน้าเว็บ |

</details>

## เล่นคนเดียวบน Java Edition

1. สร้างโลก **ใหม่** ใน Java 1.21.11 แบบ **Creative** เปิดคำสั่ง และปิด **Generate Structures** เลือก **World → Superflat → Customize → Presets** วางค่าด้านล่างแล้วกดยืนยัน

   ~~~text
   minecraft:bedrock,58*minecraft:stone,4*minecraft:dirt,minecraft:grass_block;minecraft:plains
   ~~~

2. สร้างโลกแล้วออกมาหน้ารายชื่อโลก เลือกโลกนั้น กด **Edit → Open World Folder** คัดลอกโฟลเดอร์ [if_buu_1to1](world/datapacks/if_buu_1to1) จากโปรเจกต์ไปไว้ใน **datapacks** ของโลก เมื่อเปิด **datapacks/if_buu_1to1** ต้องเห็น **pack.mcmeta** และ **data**
3. เข้าโลกเดิม แล้วพิมพ์คำสั่งชุดนี้ใน **ช่องแชตในเกม** รอสักครู่หลังบรรทัดที่สาม ให้ใช้กับโลกใหม่เท่านั้น เพราะคำสั่งสร้างจะเขียนทับบล็อกในพื้นที่

   ~~~mcfunction
   /reload
   /tp @s 31 0 5
   /forceload add -64 -56 84 60
   /execute positioned 0 0 0 run function if_buu:build_all
   ~~~

## เที่ยวแต่ละชั้น

![ภาพตัดชั้น 7 เห็นผังห้องเรียน โถงลิฟต์ และห้องแล็บ](docs/images/readme-floor-07.png)

*ภาพตัดชั้น 7 เรนเดอร์จากบล็อกชุดเดียวกับที่ใช้ในเกม*

พิมพ์ `/trigger if_floor set 7` ในช่องแชตเพื่อไปชั้น 7 ใช้เลข **1–11** สำหรับชั้นบนดิน หรือ **99** สำหรับ B1 บนเซิร์ฟเวอร์ ผู้ดูแลส่งเมนูเลือกชั้นแบบคลิกได้ด้วย `execute as @a run function if_buu:elevator_menu` ในหน้าต่างเซิร์ฟเวอร์

| ชั้น | พื้นที่ที่เดินชมได้ |
| --- | --- |
| B1 | ลานจอดรถใต้ดิน |
| 1–2 | หลังคาโค้งทางเข้า โถงกิจกรรม สโมสรนิสิต ห้องสมุด และสำนักงาน |
| 3–6 | ห้องคอมพิวเตอร์ ห้องเรียน และห้องบรรยาย |
| 7 | DMI Lab, FabLab / Vision Lab และ Creative Co-Working |
| 8–9 | ห้องวิจัย Eastern Software Park และห้องพักอาจารย์ |
| 10–11 | ห้องประชุมและห้องอเนกประสงค์ 280 ที่นั่ง |

[รายชื่อห้องแต่ละชั้น](docs/03-floor-directory.md) · [วิธีวัดและวางผังอาคารลงกริด](docs/04-plan-registration.th.md)

## เกี่ยวกับโมเดล

โครงการนี้สร้างขึ้นสำหรับงาน **BUU Open House & Innovation Hub 2026** โมเดล v4 ใช้ฐาน 51 × 36 ม. จากแนวเสาและภาพดาวเทียม ความสูงชั้นทั่วไปประมาณ 4.35 ม. พื้นที่ B1 เป็นผังจำลอง ชั้น 9 อ้างอิงผังย่อ และตำแหน่ง DMI Lab ใช้ห้อง IF-7T04 ระหว่างรอยืนยันเลขห้อง

- [รายละเอียดสถาปัตยกรรมและวัสดุในเกม](docs/02-architectural-spec.md)
- [บัญชีแหล่งข้อมูลอาคารและความเชื่อมั่นของตัวเลข](docs/05-source-inventory.th.md)
- [โค้ดโมเดล Python](scripts/building.py), [ตัวสร้าง datapack](scripts/generate_datapack.py) และ [คู่มือดูแลเซิร์ฟเวอร์](server/README.md)

ภาพอาคารและภาพตัดเรนเดอร์จากบล็อกของโครงการ ตราสัญลักษณ์มาจาก [หน้าตราและสัญลักษณ์ของคณะ](https://www.informatics.buu.ac.th/?page_id=133) ดู [แนวทางการใช้ตราของมหาวิทยาลัย](https://www.buu.ac.th/buuasset/) [สัญญาอนุญาต MIT](LICENSE) ครอบคลุมโค้ดและโมเดล ส่วนตราสัญลักษณ์เป็นสิทธิ์ของคณะและมหาวิทยาลัย
