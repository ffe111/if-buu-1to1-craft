# ข้อกำหนดทางสถาปัตยกรรมและ Block Palette (Verified from Photos)

## 1. มิติและสเกล (1 Block = 1 Meter)
* **ทิศ:** ด้านบนของแปลน = เหนือ (`-Z`), ถนนเฟื่องฟ้า = ตะวันออก (`+X`)
* **ฐาน:** 51 (ตะวันออก–ตก) × 36 (เหนือ–ใต้) บล็อก, หอสูงลึก 25 บล็อก, ช่วงเสาฝั่งตะวันออก 9 ม. สามช่วง
* **ระดับพื้น** คำนวณจาก 4.35 ม. ต่อชั้นแล้วปัดเป็นบล็อก (คลาดจากค่าคำนวณไม่เกิน 0.5 ม.) ค่า `Y` เป็นพิกัดโลก ผิวถนนอยู่ที่ `-1`

| ชั้น | B1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | หลังคา |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Y` ของพื้น | -4 | 1 | 5 | 10 | 14 | 18 | 23 | 27 | 31 | 36 | 40 | 44 | 52 |

* หลังคาโค้งของ Podium อยู่ที่ระดับพื้นชั้น 6; กล่องแผงสีเทาคือชั้น 4–5; แถบกระจกเข้มคือชั้น 3
* ปีกตะวันตกเฉียงเหนือสูงถึงหลังคาชั้น 9; กล่องกระจกมุมคือชั้น 8–9

---

## 2. Block Palette (ข้อมูลอ้างอิงตอนออกแบบ)

> บล็อกที่ใช้จริงใน v4.0 กำหนดไว้ใน `scripts/building.py`

### ภายนอกอาคาร (Exterior)
* **โครงสร้างคานขาว / ขอบพื้นแต่ละชั้น:** `minecraft:smooth_quartz`, `minecraft:white_concrete`, `minecraft:smooth_quartz_slab`
* **ผนังคอนกรีตเทาอ่อน (Shear Wall & Podium Box):** `minecraft:light_gray_concrete`, `minecraft:polished_andesite`
* **ผนังและหลังคาส่วนบนเทาเข้ม / ป้ายชั้น 11:** `minecraft:gray_concrete`, `minecraft:polished_deepslate`, `minecraft:deepslate_tile_slab`
* **แถบสีน้ำเงินซิกเนเจอร์ (Vertical Core & Podium Accents):** `minecraft:blue_concrete`, `minecraft:lapis_block`
* **ระแนงกันแดดด้านข้าง (Charcoal Louvers/Screens):** `minecraft:blackstone_wall`, `minecraft:deepslate_brick_wall`, `minecraft:iron_bars` (หรือ `minecraft:tinted_glass`)
* **กระจก Curtain Wall:** `minecraft:light_blue_stained_glass` ผสม `minecraft:cyan_stained_glass` และกรอบ `minecraft:black_concrete`
* **หลังคาโค้งรูปตัว C หน้าอาคาร:** `minecraft:smooth_quartz_stairs` / `minecraft:light_gray_concrete` / `minecraft:iron_trapdoor` (ทำร่องซี่โค้งด้านข้าง)
* **แผงโซลาร์เซลล์บนดาดฟ้า:** `minecraft:daylight_detector` (mode=inverted สีน้ำเงินเข้ม) หรือ `minecraft:blue_glazed_terracotta`

### ภายในอาคาร (Interior — อ้างอิงจาก `1stFloor.jpg`, `11thFloor.jpg`)
* **พื้นกระเบื้องลายตารางสุ่ม (Signature Floor):** `minecraft:smooth_sandstone` / `minecraft:bone_block` (พื้นสีครีมอ่อน) แซมด้วย `minecraft:light_gray_concrete` และ `minecraft:gray_concrete` แบบสุ่ม 1×1 และ 2×2 บล็อก + บล็อกกระจก `minecraft:glass` เหนือโคมไฟ
* **ผนังภายในและเสา:** `minecraft:white_concrete` (ด้านล่างขอบบัวใช้ `minecraft:gray_concrete`)
* **ฝ้าเพดานและไฟ Downlight:** `minecraft:white_concrete` เจาะฝัง `minecraft:sea_lantern` หรือ `minecraft:pearlescent_froglight`
* **ตู้สายฉีดน้ำดับเพลิง:** `minecraft:red_concrete` + `minecraft:iron_trapdoor`

### พื้นที่รอบอาคาร (Site & Roads — อ้างอิงจาก `Front.jpg`)
* **ถนนเฟื้องฟ้า:** `minecraft:gray_concrete` / `minecraft:black_concrete` เส้นจราจร `minecraft:yellow_concrete` / `minecraft:white_concrete`
* **ทางเท้าลายอิฐแดง-เทา:** `minecraft:bricks` สลับ `minecraft:andesite`
* **ลานจอดรถ & ทางเข้า:** `minecraft:light_gray_concrete` คาดเส้นนำสายตาด้วย `minecraft:smooth_quartz`
