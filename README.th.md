<div align="center">

# 🏛️ IF-BUU 1:1 Craft

**เดินสำรวจอาคารมหาวิทยาลัยจริง 11 ชั้น ทีละบล็อก**

โมเดล Minecraft สเกล 1:1 ของอาคารคณะวิทยาการสารสนเทศ มหาวิทยาลัยบูรพา (BUU)
สร้างด้วยโค้ด Python ทั้งหลัง สำหรับงาน **BUU Open House & Innovation Hub 2026**

[English](README.md) | [ภาษาไทย](README.th.md)

[![Minecraft](https://img.shields.io/badge/Minecraft%20Java-1.21.11-4E9A06?style=for-the-badge&logo=minecraft&logoColor=white)](https://www.minecraft.net/)
[![PaperMC](https://img.shields.io/badge/Server-PaperMC-2B7DE9?style=for-the-badge)](https://papermc.io/)
[![BlueMap](https://img.shields.io/badge/3D%20Web%20Map-BlueMap-00B4D8?style=for-the-badge)](https://github.com/BlueMap-Minecraft/BlueMap)
[![Scale](https://img.shields.io/badge/Scale-1%20block%20%3D%201%20m-F59E0B?style=for-the-badge)](#-ตัวเลขของอาคาร)
[![Release](https://img.shields.io/badge/Release-v4.0.0-7C3AED?style=for-the-badge)](#-มีอะไรใหม่ใน-v40)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)](LICENSE)

<br/>

<img src="docs/images/v4-model-ne.png" alt="ภาพเรนเดอร์อาคาร IF-BUU v4.0 มองจากทิศตะวันออกเฉียงเหนือ" width="820"/>

*v4.0 เรนเดอร์จากคำสั่งวางบล็อกของ datapack โดยตรง (โมเดลตรวจแบบออฟไลน์ มุมตะวันออกเฉียงเหนือ)*

</div>

---

## ✨ ทำอะไรได้บ้าง

* 🚶 **เดินเข้าจากถนน** ขึ้นบันไดหน้า ลอดหลังคาโค้ง เข้าสู่โถงอาคาร
* 🛗 **ขึ้นลิฟต์** จากชั้นใต้ดินถึงชั้น 11 โดยไม่ต้องมีสิทธิ์ผู้ดูแล
* 🚪 **ตามหาห้อง 84 ห้อง** พร้อมเลขห้องจริง ทั้งห้องคอมพิวเตอร์ ห้องบรรยาย ห้องสมุด ห้องวิจัย และห้องโถง 280 ที่นั่ง
* 🔬 **แวะชั้น 7** DMI Lab, FabLab / Vision Lab และ Creative Co-Working
* 🧊 **หมุนดูโมเดลในเบราว์เซอร์:** ดาวน์โหลด [`docs/model-review.html`](docs/model-review.html) แล้วเปิดได้เลย ไม่ต้องมี Minecraft หรือเซิร์ฟเวอร์
* 🗺️ **ดูผ่านเว็บ** ด้วย BlueMap เมื่อรันเซิร์ฟเวอร์

## 🆕 มีอะไรใหม่ใน v4.0

รอบนี้**วางผังใหม่ทั้งหลัง** ไม่ได้แก้ต่อจากของเดิม

| | v3.x | v4.0 |
| :--- | :--- | :--- |
| ฐานอาคาร (ตะวันออก–ตก × เหนือ–ใต้) | ราว 49 × 54 บล็อก ลึกเกินจริง | **51 × 36** อ้างอิงกริดเสาและภาพดาวเทียม |
| แปลนแต่ละชั้น | วางด้วยการกะ | ดัดแปลน 10 แผ่นลงกริดเมตรเดียวกัน (คลาดเคลื่อนเฉลี่ย 0.07–0.18 ม.) |
| ความสูงชั้น | 5–7 บล็อก | ราว 4.35 ม. ปัดเป็นบล็อกรายชั้น |
| ทิศ | ภายในหันผิด 90° | ด้านบนของแปลนเป็นทิศเหนือทุกชั้น |
| รอบอาคาร | ประมาณ | ถนนทางเดียววนรอบตึก จุดจอดส่งใต้ตึก ลานมอเตอร์ไซค์ ถนนเฟื้องฟ้า |
| การตรวจในเซิร์ฟเวอร์ | 13 ข้อ | **ผ่าน 139 / 139** (ป้ายห้อง จุดวาร์ปลิฟต์ บล็อกสำคัญ) |

## 🏢 แต่ละชั้นมีอะไร

| ชั้น | พื้นที่และห้อง |
| :---: | :--- |
| **B1** | ลานจอดรถใต้ดิน *(ยังไม่มีผัง เป็นพื้นที่จำลองไว้ก่อน)* |
| **1F** | โถงกิจกรรม สโมสรนิสิต `IF-109` ห้องควบคุมและห้องเครื่อง จุดจอดส่งใต้ตึก |
| **2F** | ห้องสมุด สำนักงาน ห้องคณบดีและผู้บริหาร ห้องประชุม `IF-212` ระเบียงมีหลังคา |
| **3F** | ห้องคอมพิวเตอร์ `IF-3C01`–`3C04` ห้องบรรยาย `IF-3M210` |
| **4F** | ห้องคอมพิวเตอร์ `IF-4C01`–`4C04` ห้องแม่ข่าย ห้องบรรยาย `IF-4M210` |
| **5F** | ห้องเรียน `IF-5T01`–`5T05` ห้องบรรยายสูง 2 ชั้น `IF-5M210` |
| **6F** | ห้องเรียน `IF-6T01`–`6T05` |
| **7F** | ★ DMI Lab, FabLab / Vision Lab, Creative Co-Working, `IF-7T01`, `IF-7T05` |
| **8F** | ห้องวิจัย CIL, MCI, KST, MADI, ISERL และ Eastern Software Park |
| **9F** | ห้องพักอาจารย์ |
| **10F** | ห้องประชุม `IF-10M32`, `10M56`, `10M60` |
| **11F** | `IF-1109` และห้องอเนกประสงค์ 280 ที่นั่ง `IF-11M280` |

## 📐 ตัวเลขของอาคาร

| รายการ | ค่า | ความเชื่อถือ |
| :--- | :--- | :--- |
| ผู้ออกแบบ / สร้างเสร็จ | Architects 110, พ.ศ. 2560 | ข้อมูลเผยแพร่ |
| พิกัด | `13.281348° N, 100.924111° E` จ.ชลบุรี | ตรวจสอบแล้ว |
| ฐานอาคาร | 51 × 36 ม. ฝั่งตะวันออกมีช่วงเสา 9 ม. สามช่วง | วัดจากแปลนและภาพดาวเทียม |
| จำนวนชั้น | 11 ชั้น + ชั้นใต้ดิน | ข้อมูลเผยแพร่ |
| ความสูงชั้น | ราว 4.35 ม. | **ค่าประมาณ** (±0.2 ม.) จากคลิปโดรน |
| พื้นที่ | ชั้น 1–11 = 16,739 ตร.ม. (รวม B1 ราว 17,900) เทียบกับ 18,309 ตร.ม. ที่เผยแพร่ | ใกล้เคียง ไม่ได้บังคับให้ตรง |
| แกนในเกม | `+X` ตะวันออก (ถนนเฟื้องฟ้า), `-Z` เหนือ, ผิวถนน `y = -1` | — |

แหล่งที่มาและความน่าเชื่อถือของแต่ละข้อ: [บัญชีข้อมูลอาคาร](docs/05-source-inventory.th.md)

## 🛠️ วิธีเริ่มใช้งาน

### แบบที่ 1 — ใช้แค่ Datapack (เล่นคนเดียวหรือเซิร์ฟเวอร์ของตัวเอง)

ทดสอบบน Java **1.21.11** ให้ใช้**โลก Superflat สำรองในโหมด Creative ที่เปิดสูตรโกง** เพราะการสร้างจะเขียนทับบล็อกรอบตัว

1. คัดลอก `world/datapacks/if_buu_1to1/` ไปไว้ในโฟลเดอร์ `datapacks/` ของโลก แล้วพิมพ์ `/reload`
2. ยืนบนพื้นราบตรงที่ต้องการสร้าง แล้วพิมพ์
   ```mcfunction
   /forceload add ~-60 ~-54 ~82 ~58
   /function if_buu:build_all
   ```

### แบบที่ 2 — เซิร์ฟเวอร์ Open House เต็มรูปแบบ

ต้องมี Python 3.10 ขึ้นไป และ Java 21 ขึ้นไป

```bash
git clone https://github.com/ffe111/if-buu-1to1-craft.git
cd if-buu-1to1-craft
python server/setup_server.py        # PaperMC, Geyser, Floodgate, ViaVersion, BlueMap, FAWE + datapack
```

สร้างไฟล์ `server/eula.txt` ใส่ข้อความ `eula=true` (หลังอ่าน [Minecraft EULA](https://www.minecraft.net/eula)) เปิด `server/start_server.bat` แล้วพิมพ์ใน Console

```mcfunction
forceload add -64 -56 84 60
execute positioned 0 0 0 run function if_buu:build_all
setworldspawn 31 0 5
```

| เข้าจาก | ที่อยู่ |
| :--- | :--- |
| Java Edition 1.21.11 | `<IP เซิร์ฟเวอร์>:25565` |
| เว็บเบราว์เซอร์ (BlueMap) | `http://<IP เซิร์ฟเวอร์>:8100` |
| Bedrock (มือถือ / แท็บเล็ต) | `<IP เซิร์ฟเวอร์>` พอร์ต `19132` — ล็อกอินด้วยบัญชี Microsoft ไม่ต้องมีบัญชี Java |

สำหรับ BlueMap ให้ตั้ง `accept-download: true` ใน `server/plugins/BlueMap/core.conf` แล้วพิมพ์ `bluemap reload`

### 🛗 คำสั่งลิฟต์

```mcfunction
/trigger if_floor set 7     # 1–11 = ชั้น, 99 = ชั้นใต้ดิน
```

ผู้ดูแลส่งเมนูเลือกชั้นแบบกดได้ให้ทุกคนด้วย `/execute as @a run function if_buu:elevator_menu`

## ⚙️ สร้างขึ้นมาอย่างไร

```
แปลนหนีไฟ ───────┐
ภาพดาวเทียม ─────┼─► rectify_plans.py ─► building.py ─► generate_datapack.py ─► Minecraft datapack
ภาพถ่าย & 360° ──┘                            │
                                              └─► preview_model.py ─► หน้าโมเดล 3 มิติแบบออฟไลน์
```

ทุกบล็อกมาจากโค้ด ผนังผิดตรงไหนก็แก้บรรทัดเดียวแล้วสร้างใหม่

```text
├── scripts/
│   ├── building.py               # ตัวอาคาร เขียนเป็นเมตรบนกริดเสา
│   ├── generate_datapack.py      # บริเวณรอบตึก ลิฟต์ และเขียนไฟล์ datapack
│   ├── rectify_plans.py          # ดัดภาพแปลนลงกริดเมตร
│   ├── preview_model.py          # สร้าง docs/model-review.html
│   └── ...                       # ตัวช่วยดาวน์โหลดข้อมูลอ้างอิง / OSM
├── world/datapacks/if_buu_1to1/  # Datapack พร้อมใช้
├── server/                       # สคริปต์ติดตั้ง ไฟล์ตั้งค่าตัวอย่าง และชุดทดสอบ
├── docs/                         # แผนงาน สเปกบล็อก ทำเนียบห้อง การวางผัง แหล่งข้อมูล
└── data/building_spec.json       # ขนาดอาคารในรูปแบบที่โปรแกรมอ่านได้
```

รันชุดทดสอบในเซิร์ฟเวอร์ (เปิดและปิดเซิร์ฟเวอร์เอง จึงต้องปิดตัวที่รันอยู่ก่อน)

```bash
python server/test_server.py
```

## 🚧 ข้อจำกัดที่ยังมี

ยินดีรับความช่วยเหลือ ทุกข้อต้องใช้ข้อมูลจากสถานที่จริง

- [ ] **ชั้นใต้ดิน:** ยังไม่มีแปลน และยังไม่ใส่ทางรถลงเพราะไม่รู้ตำแหน่ง
- [ ] **ชั้น 9:** ขนาดห้องมาจากผังย่อ ไม่ใช่แปลนตามสัดส่วน
- [ ] **เลขห้อง DMI Lab:** วางไว้ที่ `IF-7T04` ชั่วคราว
- [ ] **ความสูงชั้น:** รอแบบก่อสร้างจริงหรือการวัดหน้างาน
- [ ] **ด้านตะวันตก:** อ้างอิงจากภาพดาวเทียมมุมเอียงเท่านั้น
- [ ] **ทดสอบบนอุปกรณ์ Bedrock จริง:** การเข้าเกมและลิฟต์ทดสอบด้วยไคลเอนต์จำลองในเครื่องเดียวกันแล้ว ยังไม่ได้ลองมือถือหรือแท็บเล็ตที่ล็อกอินบัญชี Microsoft
- [ ] **ลูกเล่นงาน Open House:** NPC นำชมและจุดตอบคำถาม

## 🎉 BUU Open House & Innovation Hub 2026

> *"Informatics – A Place Fostering Your Creative Innovations"*
> ค้นพบตัวตน สร้างอนาคต ไปกับโลกเทคโนโลยีไร้ขีดจำกัด

* 📅 **20–21 พฤศจิกายน พ.ศ. 2569** เวลา 09.00–16.30 น.
* 📍 หอประชุมธำรงบัวศรี และ**ชั้น 7 อาคารคณะวิทยาการสารสนเทศ ม.บูรพา**
* 🔬 AI Vision in Action · Robot Arm Controls *(Vision Lab)* · AI/AR/VR Testing · Industry 5.0 Demo *(DMI Lab)*
* 🌐 [informatics.buu.ac.th](https://informatics.buu.ac.th)

## 🙏 แหล่งข้อมูลและเครดิต

* [หน้าโครงการของ Architects 110](https://www.architects110.com/project/lecture-center-administrative-office-faculty-informatics-burapha-university/) — แบบและภาพถ่าย
* [Informatics 360 VR Tour](https://www.informatics.buu.ac.th/?page_id=6718) และเอกสารเผยแพร่ของคณะ
* [คลิปของคณะที่มีภาพโดรน](https://youtu.be/sZNbqHN57PM)
* Esri World Imagery (รวม Wayback) และ Google Open Buildings
* [PaperMC](https://papermc.io/), [GeyserMC](https://geysermc.org/), [BlueMap](https://github.com/BlueMap-Minecraft/BlueMap), [FastAsyncWorldEdit](https://github.com/IntellectualSites/FastAsyncWorldEdit)

สัญญาอนุญาต MIT ครอบคลุมโค้ดและโมเดลใน repository นี้ ภาพถ่ายและเอกสารของบุคคลอื่นเป็นของเจ้าของเดิมและไม่ได้นำมาเผยแพร่ซ้ำ

---

<div align="center">

⭐ **อยากสร้างอาคารของตัวเองเป็นบล็อกบ้าง? กด Star แล้วนำไปต่อยอดได้เลย**

</div>
