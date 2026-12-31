# ติดตั้งสกิลใน Claude Code

[กลับ README](README.md)

สกิลคือโฟลเดอร์ที่มีไฟล์ `SKILL.md` วางได้สองที่
- ระดับผู้ใช้ (ใช้ได้ทุกโปรเจกต์): `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`)
- ระดับโปรเจกต์ (ใช้เฉพาะโปรเจกต์นั้น): `<PROJECT>/.claude/skills/`

รันคำสั่งจากโฟลเดอร์ชุดนี้ (โฟลเดอร์ที่มี `README.md`) คำสั่งด้านล่าง**ข้ามสกิลที่มีชื่อเดียวกันอยู่แล้ว** ไม่เขียนทับ ถ้าต้องการรุ่นใหม่ ให้ย้ายโฟลเดอร์สกิลเดิมไปสำรองไว้ที่อื่นก่อน แล้วรันซ้ำ

## Windows (PowerShell)
```powershell
# ระดับผู้ใช้ (ถ้าต้องการระดับโปรเจกต์ เปลี่ยนเป็น "C:\path\to\project\.claude\skills")
$dst = "$env:USERPROFILE\.claude\skills"

New-Item -ItemType Directory -Force $dst | Out-Null
Get-ChildItem .\skills -Directory | ForEach-Object {
  $to = Join-Path $dst $_.Name
  if (Test-Path -LiteralPath $to) { Write-Warning "skip (exists): $($_.Name)" }
  else { Copy-Item -LiteralPath $_.FullName -Destination $to -Recurse; "installed: $($_.Name)" }
}
```

## macOS / Linux (และ Git Bash)
```bash
# ระดับผู้ใช้ (ถ้าต้องการระดับโปรเจกต์ เปลี่ยนเป็น "/path/to/project/.claude/skills")
dst="$HOME/.claude/skills"

mkdir -p "$dst"
for d in skills/*/; do
  n=$(basename "$d")
  if [ -e "$dst/$n" ]; then echo "skip (exists): $n"
  else cp -R "skills/$n" "$dst/$n" && echo "installed: $n"; fi
done
```

เปิด Claude Code ใหม่ แล้วพิมพ์ `/` จะเห็นชื่อ `puppet-...` หรือถามตรงๆ เช่น "ใช้สกิล puppet-head-turn ดูว่าหันหน้าเราผิดตรงไหน"

## แทนค่าตัวอย่าง
| ในสกิล | หมายถึง |
|---|---|
| `<PROJECT>` | โฟลเดอร์โปรเจกต์หุ่นของคุณ |
| `<SKILLS>` | โฟลเดอร์ที่ติดตั้งสกิล |
| `<TOOLS>` | โฟลเดอร์เครื่องมือภายนอกของคุณ (เช่นโมเดลกระดูก) |
| `qa/...`, `app/...`, `tools/...` | ไฟล์ของโปรเจกต์ต้นทาง **ไม่ได้รวมมา** |

## สิ่งที่ต้องมีสำหรับสคริปต์
- Node.js; Playwright กับ Chrome สำหรับสคริปต์ที่เปิดหน้าเว็บ (ตั้งตัวแปร `PLAYWRIGHT` หรือ `PLAYWRIGHT_DIR` ถ้าติดตั้งไว้ที่อื่น)
- Python 3; สคริปต์ภาพต้องใช้ `pillow`, `numpy` และบางตัว `opencv-python`
- Git Bash หรือ bash สำหรับ `gate.sh`

คำสั่งข้างต้นทดลองกับโฟลเดอร์ทดสอบบน Windows (PowerShell 5.1 และ Git Bash) แล้ว ยังไม่ได้ทดลองบน macOS หรือ Linux
