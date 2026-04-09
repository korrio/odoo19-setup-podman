# Odoo 19 Thai Business - Quick Reference Card
## CRM | Sales | Accounting | Finance | POS

---

## 🚀 Quick Start

```bash
# Navigate to setup directory
cd odoo19-setup

# Start all services
podman-compose up -d

# Access Odoo
open http://localhost:8070

# Stop services
podman-compose down

# View logs
podman-compose logs -f

# Run auto-configuration
python3 configure_thai_business.py
```

---

## 📊 Default Access

| Item | Value |
|------|-------|
| URL | http://localhost:8070 |
| Database | odoo-thai-business |
| Username | admin@example.com |
| Password | admin |

---

## 📦 Installed Modules

### Core Modules (Auto-installed)
| Module | Description | Path |
|--------|-------------|------|
| **CRM** | Customer Relationship Management | CRM |
| **Sales** | Sales Orders & Quotations | Sales |
| **Accounting** | Full Accounting | Invoicing |
| **POS** | Point of Sale | Point of Sale |
| **Inventory** | Stock Management | Inventory |
| **Purchase** | Purchase Orders | Purchase |
| **Project** | Project Management | Project |

### Thai Localization
| Module | Description |
|--------|-------------|
| **l10n_th** | Thailand Accounting Localization |
| **l10n_th_reports** | Thai Tax Reports (optional) |

---

## 🇹🇭 Thai Chart of Accounts Structure

```
1xxxxx - Assets (สินทรัพย์)
   11xxx - Current Assets
   12xxx - Receivables
   15xxx - Inventory
   16xxx - Fixed Assets

2xxxxx - Liabilities (หนี้สิน)
   21xxx - Payables
   22xxx - Tax Payables
   24xxx - Accruals

3xxxxx - Equity (ส่วนของผู้ถือหุ้น)
   31xxx - Share Capital
   32xxx - Retained Earnings

4xxxxx - Revenue (รายได้)
   41xxx - Sales Revenue
   42xxx - Service Revenue

5xxxxx - Expenses (ค่าใช้จ่าย)
   51xxx - COGS
   52xxx - Operating Expenses
```

---

## 💰 Thai Tax Configuration

### VAT 7%
```
Name: VAT 7% (Output/ภาษีขาย)
Rate: 7%
Type: Sales

Name: VAT 7% (Input/ภาษีซื้อ)
Rate: 7%
Type: Purchase
```

### Withholding Tax (หัก ณ ที่จ่าย)
```
WHT 3%  - Service fees (ค่าบริการ)
WHT 5%  - Rent (ค่าเช่า)
WHT 10% - Dividend (เงินปันผล)
WHT 15% - Interest (ดอกเบี้ย)
WHT 2%  - Advertising (ค่าโฆษณา)
```

---

## 📑 Key Thai Reports

| Report | Path | Usage |
|--------|------|-------|
| VAT Report (ภ.พ.30) | Invoicing → Reports → Tax Report | Monthly filing |
| Withholding Tax | Invoicing → Reports → WHT | Monthly filing |
| Balance Sheet (งบดุล) | Invoicing → Reports → Financial Reports | Financial analysis |
| P&L Statement (งบกำไร) | Invoicing → Reports → Financial Reports | Performance review |

---

## 📊 CRM Pipeline Stages

```
ใหม่ (New) → ติดต่อแล้ว (Contacted) → มีศักยภาพ (Qualified) 
→ เสนอราคา (Proposition) → ต่อรองราคา (Negotiation) → ชนะ (Won)
```

---

## 💳 POS Payment Methods

- เงินสด (Cash)
- บัตรเครดิต (Credit Card)
- เงินโอน (Bank Transfer)
- พร้อมเพย์ (PromptPay)
- QR Code

---

## 🏦 Pre-configured Banks

| Bank | Account Number |
|------|----------------|
| SCB (ไทยพาณิชย์) | 123-4-56789-0 |
| KBank (กสิกรไทย) | 098-7-65432-1 |
| BBL (กรุงเทพ) | - |
| KTB (กรุงไทย) | - |

---

## 🔑 Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Save | Ctrl + S |
| Discard | Ctrl + D |
| Create New | Ctrl + N |
| Edit | Ctrl + E |
| Delete | Ctrl + Shift + D |
| Search | Ctrl + K |
| Previous Record | Alt + ← |
| Next Record | Alt + → |

---

## 🐛 Common Issues & Solutions

### Issue: Cannot create database
```bash
podman-compose restart db
sleep 10
podman-compose restart odoo
```

### Issue: Module not found
```
Apps → Menu → Update Apps List
```

### Issue: Tax calculation incorrect
**Check:**
1. Tax configuration on product
2. Fiscal position settings
3. Partner tax ID

### Issue: POS session won't open
**Solution:** Ensure payment methods are configured
```
Point of Sale → Configuration → Payment Methods
```

---

## 📞 Support Contacts

- **Odoo Help:** https://www.odoo.com/forum/help-1
- **Thai Odoo Community:** https://www.facebook.com/groups/odoothailand/
- **Revenue Department:** 0-2272-8000

---

## 📝 Setup Checklist

- [ ] Podman installed
- [ ] Images pulled
- [ ] Containers running
- [ ] Database created
- [ ] Demo data loaded
- [ ] Thai modules installed (l10n_th)
- [ ] configure_thai_business.py executed
- [ ] Chart of accounts configured
- [ ] Tax rates set up
- [ ] POS payment methods configured
- [ ] Test transactions posted

---

*Keep this card handy during training!*
*Version: Odoo 19 Thai Business*
