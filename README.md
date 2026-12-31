# คู่มือทำหุ่นอนิเมะ 2D (WebGL mesh rig)

ความรู้และสกิลจากการทำหุ่นตัวละครอนิเมะ 2D ชื่อ MiraZ ตั้งแต่ออกแบบ ตัดชิ้น ริก ฟิสิกส์ แสง จนรวมเป็นหน้าเว็บไฟล์เดียว เป็นตาข่าย WebGL 2 ที่เขียนเอง **ไม่ใช่ Live2D Cubism**

## สำหรับใคร
- คนที่อยากทำหุ่น 2D ขยับได้บนเว็บ หรือทำ Live2D และอยากได้หลักการกับตัวเลขอ้างอิง
- คนที่ใช้ Claude Code หรือผู้ช่วย AI อื่นช่วยทำริก

## อ่านก่อน: ความซื่อตรงเรื่องที่มา
- เครื่องมือ โค้ด ภาพตัวละคร และบันทึกของโครงการทำโดย**มีผู้ช่วย AI ร่วมทำอย่างมาก** (เขียนโค้ด สร้างและแก้ภาพ ศึกษาคลิป เขียนบันทึก) ชุดนี้ก็เช่นกัน
- ริก**ยังอยู่ระหว่างพัฒนา** หลายเรื่องยังไม่พิสูจน์ (ดูด้านล่าง) ตัวเลขเป็นจุดเริ่มต้น ไม่ใช่มาตรฐาน
- **ยังไม่ได้กำหนดสัญญาอนุญาต (license)** จนกว่าจะกำหนด ขอให้ถือว่าสงวนสิทธิ์ทั้งหมด อ่านได้ แต่อย่านำไปเผยแพร่หรือดัดแปลงต่อโดยไม่ได้รับอนุญาตจากเจ้าของ

## ใช้สามแบบ
1. **อ่านเอง** เริ่มที่ [00 ภาพรวม](guide/00-overview.md) แล้วอ่านตามลำดับ
2. **เป็นสกิลใน Claude Code** ทำตาม [INSTALL.md](INSTALL.md)
3. **กับ AI ตัวอื่น** แนบบทในคู่มือที่ตรงงาน กับ `skills/<ชื่อ>/SKILL.md` และไฟล์ใน `references/` ที่สกิลบอกให้อ่าน บอก AI ว่าค่าใน `<PROJECT>` ต้องแทนด้วยของคุณ ตัวสกิลเป็น Markdown ธรรมดา แต่ฟีเจอร์เรียกสกิลอัตโนมัติมีเฉพาะ Claude Code

## สารบัญ
| บท | เรื่อง |
|---|---|
| [00](guide/00-overview.md) | ภาพรวม หน่วย ป้ายความน่าเชื่อถือ |
| [01](guide/01-design.md) | ออกแบบตัวละครและ turnaround |
| [02](guide/02-part-cutting.md) | ตัดชิ้นและภาพซ่อน |
| [03](guide/03-mesh-bones-layers.md) | ตาข่าย กระดูก ลำดับชั้น |
| [04](guide/04-head-turn.md) | หันหน้า |
| [05](guide/05-eyes-expressions.md) | ตาและสีหน้า |
| [06](guide/06-mouth-lipsync.md) | ปากและลิปซิงก์ |
| [07](guide/07-body-arms-hands.md) | ตัว แขน มือ |
| [08](guide/08-soft-physics.md) | ผม อก ผ้า หู หาง |
| [09](guide/09-walk-balance.md) | เดินและสมดุล |
| [10](guide/10-outfits-colour-skin.md) | ชุด ทรงผม สี ผิว |
| [11](guide/11-light-scene.md) | แสงและฉาก |
| [12](guide/12-back-view.md) | ด้านหลังและการหมุน |
| [13](guide/13-testing-review.md) | ทดสอบและตรวจ |
| [14](guide/14-publish-html.md) | รวมเป็น HTML ไฟล์เดียว |
| [15](guide/15-mistakes.md) | ข้อผิดพลาดที่พบบ่อย |

## โครงโฟลเดอร์
| ที่ | เนื้อหา |
|---|---|
| [guide/](guide/00-overview.md) | คู่มือภาษาไทย 16 ไฟล์ |
| `skills/` | สกิล 15 ชุด (ภาษาอังกฤษเป็นหลัก) พร้อมสคริปต์ |
| [knowledge/](knowledge/SOURCES.md) | บันทึกศึกษาและรายการแหล่งที่มา |
| [INSTALL.md](INSTALL.md) | วิธีติดตั้ง |

## สกิลและสคริปต์
| สกิล | สคริปต์ | ต้องใช้หน้า MiraZ หรือไม่ |
|---|---|---|
| [puppet-character-design](skills/puppet-character-design/SKILL.md) | figcheck.py | ไม่ |
| [puppet-part-cutting](skills/puppet-part-cutting/SKILL.md) | layercheck.py | ไม่ |
| [puppet-head-turn](skills/puppet-head-turn/SKILL.md) | turn-table.cjs | ต้องใช้ |
| [puppet-expression-acting](skills/puppet-expression-acting/SKILL.md) | - | |
| [puppet-mouth-tongue](skills/puppet-mouth-tongue/SKILL.md) | - | |
| [puppet-body-acting](skills/puppet-body-acting/SKILL.md) | - | |
| [puppet-soft-physics](skills/puppet-soft-physics/SKILL.md) | springfit.py, chest-phase.cjs | chest-phase ต้องใช้ |
| [puppet-cloth-ears-tail](skills/puppet-cloth-ears-tail/SKILL.md) | ear-tail-step.cjs | ต้องใช้ |
| [puppet-walk-locomotion](skills/puppet-walk-locomotion/SKILL.md) | walk_curves.py | ไม่ |
| [puppet-skin-shading](skills/puppet-skin-shading/SKILL.md) | - | |
| [puppet-scene-light](skills/puppet-scene-light/SKILL.md) | scene.js | ไม่ |
| [puppet-study-first](skills/puppet-study-first/SKILL.md) | clip-sheet.js (วางในหน้าคลิป) | ไม่ |
| [puppet-frame-compare](skills/puppet-frame-compare/SKILL.md) | rows.py, gainlag.py, sheet.py | ไม่ (ใช้ภาพของคุณ) |
| [puppet-review-team](skills/puppet-review-team/SKILL.md) | cards.py | ไม่ |
| [puppet-work-method](skills/puppet-work-method/SKILL.md) | gate.sh, seatrun.cjs, tilediff.py | gate และ seatrun ต้องใช้ |

สคริปต์ที่ต้องใช้หน้า MiraZ จะไม่ทำงานกับหน้าอื่นถ้าไม่ดัดแปลง เพราะอ่านตัวแปรภายในของหน้านั้น ใช้เป็นตัวอย่างวิธีวัดได้

## ไม่ได้รวมอะไร
- ตัวแอป `MiraZ.html` โค้ดริก ภาพตัวละคร ชั้นภาพ ชุด (เป็นการตัดสินใจของเจ้าของ) คำสั่งที่อ้าง `qa/`, `app/`, `tools/` ในสกิลจึงรันไม่ได้จากชุดนี้
- ภาพและเฟรมจากคลิปของผู้อื่น และภาพตัวละครของโครงการ (สกิลจึงบอกเป็นรหัสคลิปกับเวลาแทน)
- ประวัติแชต บันทึกความจำ รายงานย้อนหลังของโครงการ
- บันทึกบางส่วนที่ยังไม่ได้ยืนยันสิทธิ์ (ค่าที่วัดจากโมเดลตัวอย่างและคลิปที่โพสต์ซ้ำ)
- สคริปต์ตรวจดัชนีภาพนิ่ง และสคริปต์วัดที่ต้องใช้ไฟล์โมเดลของผู้อื่น
- สกิล `live2d-from-image` เป็นงานของผู้อื่น (MIT, ผู้เขียน shino369) หาได้จาก <https://github.com/shino369/live2d-from-image> บางสกิลอ้างชื่อนี้ไว้

## สิ่งที่ยังไม่พิสูจน์
- ด้านหลังและการหมุนตัว: ยังไม่ผ่านการตรวจซ้ำ ไม่อยู่ในหน้าใช้งาน
- อกยังขยับเป็นแผ่น เดินและมุมเอียงยังไม่เนียน (เท้าลื่นได้)
- ชุดแสง/ฉากบางส่วนยังไม่ได้สร้าง ค่าเริ่มต้นยังไม่เคยลอง
- ยังไม่ได้ลองบนมือถือหรือ iPad จริง
- การติดตามใบหน้า/ตัวยังไม่ได้ทดสอบกับคนจริง
- ไม่มีไฟล์ Live2D Cubism
- คู่ชุดกับท่าส่วนใหญ่ยังไม่ได้ดู
- ตัวเลขจากคลิปหลายค่ากะด้วยตา คลาดเคลื่อนได้ และยังไม่พิสูจน์ว่าดีที่สุดกับริกอื่น

## สิทธิ์ของแหล่งอ้างอิง
คลิป บทเรียน และงานวิจัยที่อ้างถึงเป็นของเจ้าของแต่ละราย ดู [SOURCES.md](knowledge/SOURCES.md)
