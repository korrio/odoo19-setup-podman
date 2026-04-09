# 🚀 Odoo 19 Thai Business - Quick Start Guide

## 📋 สารบัญ

1. [ระบบที่ติดตั้ง (Installed Modules)](#installed-modules)
2. [เริ่มต้นใช้งาน (Getting Started)](#getting-started)
3. [การตั้งค่าแต่ละโมดูล (Module Configuration)](#module-configuration)
4. [สคริปต์การตั้งค่า (Configuration Scripts)](#configuration-scripts)
5. [การแก้ไขปัญหา (Troubleshooting)](#troubleshooting)

---

## <a name="installed-modules"></a>📦 ระบบที่ติดตั้ง (Installed Modules)

| Module | ชื่อภาษาไทย | คำอธิบาย |
|--------|------------|---------|
| **CRM** | บริหารความสัมพันธ์ลูกค้า | Lead & Opportunity Management |
| **Sales** | การขาย | Sales Orders, Quotations |
| **Accounting** | บัญชี | Thai GAAP, VAT, WHT |
| **Finance** | การเงิน | Financial Reports |
| **POS** | จุดขาย | Point of Sale with Thai Receipt |
| **Inventory** | คลังสินค้า | Stock Management |
| **Purchase** | การจัดซื้อ | Purchase Orders |
| **Project** | โครงการ | Project Management |

---

## <a name="getting-started"></a>🚀 เริ่มต้นใช้งาน (Getting Started)

### 1. เริ่มต้นระบบ

```bash
cd odoo19-setup
./setup.sh
```

หรือเริ่มต้นด้วยคำสั่ง:

```bash
podman-compose up -d
```

### 2. รอระบบพร้อมใช้งาน (ประมาณ 2-3 นาที)

```bash
# ตรวจสอบสถานะ
podman-compose logs -f odoo
```

### 3. สร้างฐานข้อมูล

1. เปิดเบราว์เซอร์: http://localhost:8070
2. กรอกข้อมูล:
   - **Database Name**: `odoo-thai-business`
   - **Email**: `admin@example.com`
   - **Password**: `admin`
   - **Language**: `Thai (ภาษาไทย)`
   - **Country**: `Thailand`
   - ☑️ Load demonstration data
3. คลิก **Create Database**

### 4. ติดตั้งโมดูลเพิ่มเติม (ถ้าจำเป็น)

```
Apps → Search → Install:
✓ Thailand - Accounting (l10n_th)
✓ Thai Accounting Reports (l10n_th_reports) - ถ้ามี
```

### 5. รันสคริปต์ตั้งค่าอัตโนมัติ

```bash
python3 configure_thai_business.py
```

---

## <a name="module-configuration"></a>⚙️ การตั้งค่าแต่ละโมดูล

### 📊 CRM Module

#### Pipeline Stages ที่ตั้งค่าไว้:
1. ใหม่ (New) - 0%
2. ติดต่อแล้ว (Contacted) - 10%
3. มีศักยภาพ (Qualified) - 30%
4. เสนอราคา (Proposition) - 50%
5. ต่อรองราคา (Negotiation) - 80%
6. ชนะ (Won) - 100%
7. แพ้ (Lost) - 0%

#### การใช้งาน:
```
CRM → Leads → Create
CRM → Pipeline → ลากไปมาระหว่าง Stage
CRM → Reporting → Pipeline Analysis
```

---

### 💼 Sales Module

#### Sales Teams ที่สร้างไว้:
- ทีมขายกรุงเทพฯ (เป้า: 500,000 บาท)
- ทีมขายต่างจังหวัด (เป้า: 300,000 บาท)
- ทีมขายออนไลน์ (เป้า: 200,000 บาท)

#### Payment Terms ที่สร้างไว้:
- ชำระทันที (Immediate)
- 7 วัน (7 Days)
- 15 วัน (15 Days)
- 30 วัน (30 Days)
- 45 วัน (45 Days)
- สิ้นเดือนถัดไป (End of Following Month)

#### การใช้งาน:
```
Sales → Quotations → Create
Sales → Orders → Confirm
Sales → Customers → Create
```

---

### 📒 Accounting Module (Thai GAAP)

#### ผังบัญชีไทย (Chart of Accounts):
```
1xxxxx - สินทรัพย์ (Assets)
2xxxxx - หนี้สิน (Liabilities)
3xxxxx - ส่วนของผู้ถือหุ้น (Equity)
4xxxxx - รายได้ (Revenue)
5xxxxx - ค่าใช้จ่าย (Expenses)
```

#### ภาษีที่รองรับ:
- VAT 7% Output (ภาษีขาย)
- VAT 7% Input (ภาษีซื้อ)
- WHT 3% (ค่าบริการ)
- WHT 5% (ค่าเช่า)
- WHT 10% (เงินปันผล)
- WHT 15% (ดอกเบี้ย)

#### ธนาคารที่ตั้งค่าไว้:
- ธนาคารไทยพาณิชย์ (SCB) - เลขที่ 123-4-56789-0
- ธนาคารกสิกรไทย (KBank) - เลขที่ 098-7-65432-1
- ธนาคารกรุงเทพ (BBL)
- ธนาคารกรุงไทย (KTB)

#### การใช้งาน:
```
Invoicing → Customers → Invoices
Invoicing → Vendors → Bills
Invoicing → Accounting → Journal Entries
Invoicing → Reporting → Tax Report (ภ.พ.30)
```

---

### 💰 Finance Module

#### รายงานที่พร้อมใช้:
- งบทดลอง (Trial Balance)
- งบดุล (Balance Sheet)
- งบกำไรขาดทุน (Profit & Loss)
- งบกระแสเงินสด (Cash Flow)
- รายงานภาษีมูลค่าเพิ่ม (VAT Report)
- รายงานภาษีหัก ณ ที่จ่าย (WHT Report)

#### การใช้งาน:
```
Invoicing → Reporting → Financial Reports
Invoicing → Reporting → Tax Reports
```

---

### 🛒 POS Module

#### POS Configurations:
- ร้านค้าหลัก (Main Shop)
- สาขาย่อย (Branch Store)

#### วิธีการชำระเงินที่รองรับ:
- เงินสด (Cash)
- บัตรเครดิต/เดบิต
- เงินโอน (Bank Transfer)
- พร้อมเพย์ (PromptPay)
- QR Code

#### การใช้งาน:
```
Point of Sale → Dashboard → New Session
Point of Sale → Products (จัดการสินค้า)
Point of Sale → Reporting → Orders
```

#### ใบเสร็จภาษาไทย:
สามารถพิมพ์ใบเสร็จที่มี:
- ชื่อบริษัทภาษาไทย
- เลขประจำตัวผู้เสียภาษี
- ใบกำกับภาษีอย่างย่อ
- สรุป VAT

---

## <a name="configuration-scripts"></a>🔧 สคริปต์การตั้งค่า

### configure_thai_business.py

สคริปต์นี้จะตั้งค่าอัตโนมัติ:

| ส่วนที่ตั้งค่า | รายละเอียด |
|---------------|------------|
| CRM | Pipeline stages, Sample leads |
| Sales | Sales teams, Payment terms |
| Products | Sample products (7 items) |
| Accounting | Company info, Tax check, Journals |
| Bank | Thai banks, Bank accounts |
| POS | POS configurations |
| Partners | Sample customers & vendors |

#### วิธีรัน:

```bash
# หลังจากสร้างฐานข้อมูลแล้ว
python3 configure_thai_business.py
```

---

## <a name="troubleshooting"></a>🐛 การแก้ไขปัญหา

### ปัญหา: ไม่สามารถสร้างฐานข้อมูลได้
```bash
# รีสตาร์ทฐานข้อมูล
podman-compose restart db
sleep 10
podman-compose restart odoo
```

### ปัญหา: โมดูลไม่แสดง
```
Apps → Menu → Update Apps List
```

### ปัญหา: สิทธิ์การเข้าถึง (Permission)
```bash
# แก้ไขสิทธิ์
podman unshare chown -R 101:101 ./addons
podman unshare chown -R 101:101 ./config
```

### ปัญหา: พอร์ตถูกใช้งานแล้ว
```bash
# ตรวจสอบว่าอะไรใช้พอร์ต 8070
lsof -i :8070

# หรือแก้ไข podman-compose.yml เปลี่ยนพอร์ต
# ports:
#   - "8071:8069"  # เปลี่ยนจาก 8070 เป็น 8071
```

### ปัญหา: ภาษาไทยแสดงผลไม่ถูกต้อง
```
Settings → Translations → Load a Translation → Thai
```

---

## 📞 การติดต่อสนับสนุน

- **Odoo Help**: https://www.odoo.com/forum/help-1
- **Thai Odoo Community**: https://www.facebook.com/groups/odoothailand/
- **Revenue Department**: 0-2272-8000

---

## 📚 เอกสารเพิ่มเติม

| เอกสาร | รายละเอียด |
|--------|-----------|
| REQUIREMENT.md | ความต้องการระบบแบบละเอียด |
| COURSE_OUTLINE.md | หลักสูตรการอบรม 3 วัน |
| THAI_SETUP_GUIDE.md | คู่มือตั้งค่าภาษีไทย |
| THAI_CONFIG_GUIDE.md | คู่มือการตั้งค่า POS |
| QUICK_REFERENCE.md | การ์ดอ้างอิงด่วน |

---

*Last Updated: April 2026*
*Compatible with: Odoo 19.0*
