# Odoo 19 Thai Business Setup

ระบบ ERP ครบวงจรสำหรับธุรกิจไทย - พร้อมโมดูล CRM, Sales, Accounting, Finance และ POS

## 📋 เอกสารประกอบ

| เอกสาร | รายละเอียด |
|--------|-----------|
| [REQUIREMENT.md](REQUIREMENT.md) | ความต้องการระบบฉบับสมบูรณ์ |
| [QUICK_START.md](QUICK_START.md) | คู่มือเริ่มต้นใช้งาน |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | การ์ดอ้างอิงด่วน |
| [COURSE_OUTLINE.md](COURSE_OUTLINE.md) | หลักสูตรอบรม 3 วัน |
| [THAI_SETUP_GUIDE.md](THAI_SETUP_GUIDE.md) | คู่มือตั้งค่าภาษีไทย |
| [THAI_CONFIG_GUIDE.md](THAI_CONFIG_GUIDE.md) | คู่มือการตั้งค่า POS |

## 🚀 เริ่มต้นใช้งานอย่างรวดเร็ว

```bash
# 1. เริ่มต้นระบบ
./setup.sh

# 2. รอ 2-3 นาที แล้วเปิด http://localhost:8070

# 3. สร้างฐานข้อมูลด้วยข้อมูล:
#    - Database: odoo-thai-business
#    - Language: Thai
#    - Country: Thailand

# 4. ตั้งค่าอัตโนมัติ
python3 configure_thai_business.py
```

## 📦 โมดูลที่ติดตั้ง

- **CRM** - บริหารความสัมพันธ์ลูกค้า
- **Sales** - การขายและใบเสนอราคา
- **Accounting** - บัญชีตามมาตรฐานไทย (Thai GAAP)
- **Finance** - การเงินและรายงาน
- **POS** - จุดขายปลีกพร้อมใบเสร็จภาษาไทย
- **Inventory** - คลังสินค้า
- **Purchase** - การจัดซื้อ
- **Project** - การจัดการโครงการ

## ⚙️ การตั้งค่าอัตโนมัติ

สคริปต์ `configure_thai_business.py` จะตั้งค่า:

- ✅ ผังบัญชีไทย (Thai Chart of Accounts)
- ✅ ภาษี VAT 7% และ Withholding Tax
- ✅ ธนาคารไทย (SCB, KBank, BBL, KTB)
- ✅ ทีมขายและ Payment Terms
- ✅ CRM Pipeline Stages
- ✅ POS Configurations
- ✅ สินค้าตัวอย่าง
- ✅ ลูกค้าและผู้จำหน่ายตัวอย่าง

## 🌐 การเข้าถึง

| URL | คำอธิบาย |
|-----|---------|
| http://localhost:8070 | Odoo Web Interface |
| Port 5433 | PostgreSQL Database |
| Port 8073 | Longpolling |

## 🛑 คำสั่งที่ใช้บ่อย

```bash
# เริ่ม/หยุด ระบบ
podman-compose up -d
podman-compose down

# ดู logs
podman-compose logs -f

# รีสตาร์ท
podman-compose restart

# สำรองฐานข้อมูล
podman exec -it odoo19-db pg_dump -U odoo odoo-thai-business > backup.sql

# กู้คืนฐานข้อมูล
podman exec -i odoo19-db psql -U odoo -d odoo-thai-business < backup.sql
```

## 📞 การสนับสนุน

- [Odoo Thai Community](https://www.facebook.com/groups/odoothailand/)
- [Thai Revenue Department](https://www.rd.go.th/)

---

*Compatible with Odoo 19.0*
