# ดูแลเซิร์ฟเวอร์ IF-BUU 1:1 Craft

หากเพิ่งติดตั้ง ให้เริ่มจาก [คู่มือติดตั้งบน Windows](../README.th.md#ติดตั้งบน-windows-ตั้งแต่ต้น) หรือ [English setup guide](../README.md#windows-setup-from-scratch) คู่มือมีวิธีลง Python และ Java ดาวน์โหลด ZIP สร้างโลก และเข้าเล่น

## เปิดและปิดในแต่ละรอบ

- เปิด **server/start_server.bat** แล้วรอให้ขึ้น **Done** ตัวเปิดจะใช้โฟลเดอร์ **server** เป็นตำแหน่งทำงาน
- เมื่อเลิกเล่น ให้พิมพ์ `stop` ในคอนโซลเพื่อบันทึกโลกและปิดเซิร์ฟเวอร์
- คำสั่ง `if_buu:build_all` ใช้ตอนสร้างอาคารครั้งแรก หากจะสร้างซ้ำให้สำรองโฟลเดอร์ **server/world/** ก่อน เพราะคำสั่งเขียนทับบล็อกในพื้นที่

## ไฟล์และปลั๊กอินที่ใช้ดูแล

| ไฟล์ | ใช้ทำอะไร |
| --- | --- |
| **server.properties.example** | ต้นฉบับค่าเซิร์ฟเวอร์ Paper 1.21.11 และระดับพื้นของโลก |
| **server.properties** | ค่าที่ใช้จริง สคริปต์สร้างไฟล์นี้จากตัวอย่างในการติดตั้งครั้งแรก |
| **plugins/Geyser-Spigot/config.yml** | ตั้งค่าให้ผู้เล่น Bedrock เข้าได้ ค่า `bedrock.transport` ใช้ `nethernet` และ `java.auth-type` ใช้ `floodgate` ในการติดตั้งใหม่ |
| **plugins/BlueMap/core.conf** | อ่านคำอธิบายแล้วตั้ง `accept-download: true` เพื่อเปิดแผนที่เว็บ จากนั้นใช้ `bluemap reload` ในคอนโซล |
| **world/datapacks/if_buu_1to1/** | สำเนา datapack ที่ Paper ใช้งาน |

เมื่อต้องอัปเดต Geyser ให้ตรวจ [รุ่น Minecraft ที่รองรับ](https://geysermc.org/wiki/geyser/supported-versions/) และ [ดาวน์โหลดจาก GeyserMC](https://geysermc.org/download/) ปิดเซิร์ฟเวอร์ก่อนเปลี่ยน JAR และตรวจว่ามี JAR ของแต่ละปลั๊กอินเพียงไฟล์เดียว ใช้ [คู่มือ Geyser สำหรับ Paper](https://geysermc.org/wiki/geyser/setup/?host=self&platform=paper) ตรวจการตั้งค่า ViaVersion และ NetherNet หากผู้เล่น Bedrock เข้าไม่ได้

## ตรวจการสร้างอาคาร

สคริปต์ทดสอบจะเปิดเซิร์ฟเวอร์ สร้างอาคาร และตรวจป้าย จุดวาร์ปลิฟต์ และบล็อกสำคัญ ใช้ **สำเนาโปรเจกต์ที่ตั้งค่าแยกไว้** เพราะคำสั่งทดสอบเขียนลงโลกของสำเนานั้นและใช้พอร์ตเซิร์ฟเวอร์ปกติ ปิดเซิร์ฟเวอร์ที่ใช้พอร์ตชุดเดียวกันก่อน แล้วรันจากโฟลเดอร์หลักของสำเนา

~~~powershell
py -3 .\server\test_server.py
~~~
