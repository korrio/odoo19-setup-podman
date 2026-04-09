# 📋 Odoo 19 Business Requirements Document
## ระบบ ERP สำหรับธุรกิจไทย (Thai ERP System)

---

## 1. ภาพรวมโครงการ (Project Overview)

### 1.1 วัตถุประสงค์ (Objectives)
- สร้างระบบ ERP ครบวงจรสำหรับธุรกิจไทย
- รองรับการทำงานตามมาตรฐานบัญชีไทย (Thai GAAP)
- รองรับภาษีมูลค่าเพิ่ม (VAT) และภาษีหัก ณ ที่จ่าย (WHT)
- เชื่อมต่อการทำงานระหว่างแผนก Sales, CRM, Accounting, Finance และ POS

### 1.2 ขอบเขต (Scope)
| Module | Priority | Description |
|--------|----------|-------------|
| CRM | High | บริหารความสัมพันธ์ลูกค้า |
| Sales | High | การขายและใบเสนอราคา |
| Accounting | High | บัญชีตามมาตรฐานไทย |
| Finance | High | การเงินและรายงาน |
| POS | Medium | จุดขายปลีก |

---

## 2. CRM Module Requirements

### 2.1 Lead Management
```
✓ Lead Capture from multiple channels
  - Website forms
  - Email integration
  - Manual entry
  - Import from Excel
✓ Lead Scoring and Qualification
✓ Lead Assignment Rules
✓ Lead Conversion to Opportunities
```

### 2.2 Opportunity Management
```
✓ Sales Pipeline Stages
  - New → Qualified → Proposition → Negotiation → Won/Lost
✓ Expected Revenue Tracking
✓ Probability-based Forecasting
✓ Activity Scheduling (Calls, Meetings, Emails)
✓ Competitor Tracking
```

### 2.3 Customer Management
```
✓ Customer Segmentation
✓ Contact History
✓ Communication Log
✓ Task and Meeting Management
✓ Customer Portal Access
```

### 2.4 Reporting Requirements
| Report | Frequency | Purpose |
|--------|-----------|---------|
| Pipeline Analysis | Weekly | Track sales progress |
| Lead Source Analysis | Monthly | Marketing ROI |
| Activity Report | Weekly | Sales team performance |
| Revenue Forecast | Monthly | Business planning |

---

## 3. Sales Module Requirements

### 3.1 Quotation Management
```
✓ Professional Quotation Templates
✓ Multi-Currency Support (THB, USD, EUR)
✓ Product Configurator
✓ Price List Management
  - Standard Price
  - Customer Specific Price
  - Volume Discounts
  - Promotional Pricing
✓ Quotation Expiry Management
✓ Online Quotation Approval
```

### 3.2 Sales Order Management
```
✓ Sales Order Workflow
  - Draft → Sent → Confirmed → Done → Cancelled
✓ Delivery Scheduling
✓ Partial Delivery Handling
✓ Backorder Management
✓ Sales Order Link to Projects
```

### 3.3 Product Management
```
✓ Product Categories
  - Finished Goods
  - Raw Materials
  - Services
  - Digital Products
✓ Multi-warehouse Support
✓ Stock Availability Check
✓ Product Variants (Size, Color, etc.)
✓ Barcode Integration
```

### 3.4 Customer Management
```
✓ Credit Limit Control
✓ Payment Terms
  - Immediate Payment
  - 15 Days
  - 30 Days
  - 45 Days
  - End of Following Month
✓ Multiple Delivery Addresses
✓ Invoice Address Management
```

### 3.5 Pricing and Discounts
```
✓ Price Lists by Customer Group
✓ Volume-based Pricing
✓ Seasonal Promotions
✓ Loyalty Program Integration
```

---

## 4. Accounting Module Requirements (Thai Accounting)

### 4.1 Chart of Accounts (Thai GAAP)
```
✓ Thai GAAP Compliant COA
  - 1xxxxx - Assets (สินทรัพย์)
  - 2xxxxx - Liabilities (หนี้สิน)
  - 3xxxxx - Equity (ส่วนของผู้ถือหุ้น)
  - 4xxxxx - Revenue (รายได้)
  - 5xxxxx - Expenses (ค่าใช้จ่าย)
✓ Account Hierarchy Support
✓ Account Types Configuration
```

### 4.2 Tax Configuration (Thai Tax)
```
✓ Value Added Tax (VAT) 7%
  - Output VAT (ภาษีขาย)
  - Input VAT (ภาษีซื้อ)
  - VAT Exempted Products
  - Zero-rated VAT
✓ Withholding Tax (หัก ณ ที่จ่าย)
  - WHT 3% - Services (ค่าบริการ)
  - WHT 5% - Rent (ค่าเช่า)
  - WHT 10% - Dividend (เงินปันผล)
  - WHT 15% - Interest (ดอกเบี้ย)
  - WHT 2% - Advertising (ค่าโฆษณา)
✓ Tax Invoice Management
  - Full Tax Invoice (ใบกำกับภาษีเต็มรูปแบบ)
  - Abbreviated Tax Invoice (ใบกำกับภาษีอย่างย่อ)
  - Credit/Debit Notes
```

### 4.3 Accounts Receivable
```
✓ Customer Invoicing
✓ Credit Notes (ใบลดหนี้)
✓ Debit Notes (ใบเพิ่มหนี้)
✓ Customer Payments
✓ Partial Payment Handling
✓ Payment Reconciliation
✓ Aging Report
✓ Customer Statements
```

### 4.4 Accounts Payable
```
✓ Vendor Bill Recording
✓ Credit Notes from Vendors
✓ Payment Proposals
✓ Payment Batches
✓ Withholding Tax Calculation
✓ WHT Certificates (หนังสือรับรองหัก ณ ที่จ่าย)
✓ Vendor Payments
```

### 4.5 General Ledger
```
✓ Journal Entries
  - Manual Entries
  - Recurring Entries
  - Reversing Entries
  - Accrual Entries
✓ Journal Voucher Approval
✓ Multi-currency Transactions
✓ Exchange Rate Gains/Losses
```

### 4.6 Bank and Cash
```
✓ Bank Account Management
  - Thai Bank Integration (SCB, KBank, BBL, KTB, TMB)
  - Multiple Currency Accounts
✓ Bank Reconciliation
  - Import Bank Statements (Excel/MT940)
  - Auto-reconciliation
  - Manual Reconciliation
✓ Cash Management
  - Petty Cash
  - Cash Registers
✓ Check Management
  - Check Registry
  - Check Printing
```

### 4.7 Fixed Assets
```
✓ Asset Registration
✓ Depreciation Methods
  - Straight Line
  - Declining Balance
✓ Asset Disposal
✓ Asset Transfer
✓ Asset Impairment
```

### 4.8 Analytic Accounting
```
✓ Cost Centers
✓ Profit Centers
✓ Project Accounting
✓ Departmental Accounting
✓ Budget vs Actual Reporting
```

---

## 5. Finance Module Requirements

### 5.1 Financial Reporting
```
✓ Standard Reports
  - Trial Balance (งบทดลอง)
  - Balance Sheet (งบดุล)
  - Profit & Loss (งบกำไรขาดทุน)
  - Cash Flow Statement (งบกระแสเงินสด)
  - Equity Statement (งบแสดงการเปลี่ยนแปลงส่วนของผู้ถือหุ้น)
✓ Comparative Reports
✓ Consolidated Reports (Multi-company)
```

### 5.2 Thai Tax Reports
```
✓ VAT Report (ภ.พ.30)
  - Monthly Filing
  - Output VAT Summary
  - Input VAT Summary
  - Export for Filing
✓ Withholding Tax Reports
  - ภ.ง.ด.1 - Summary
  - ภ.ง.ด.3 - Individual
  - ภ.ง.ด.53 - Corporate
  - ภ.ง.ด.50 - Annual Corporate Tax
  - ภ.ง.ด.51 - Half-year Corporate Tax
✓ Electronic Filing Preparation
```

### 5.3 Management Reporting
```
✓ Budget Management
✓ Cash Flow Forecasting
✓ Financial Ratios
✓ Cost Analysis
✓ Profitability Analysis by Product/Customer/Segment
```

### 5.4 Period-End Processing
```
✓ Month-End Closing
  - Reconciliation Verification
  - Accrual Recognition
  - Prepayment Recognition
  - Depreciation Run
✓ Year-End Closing
  - Tax Provision
  - Stock Adjustment
  - Fiscal Year Lock
```

---

## 6. POS Module Requirements

### 6.1 POS Configuration
```
✓ Multiple POS Sessions
  - Main Store (สาขาหลัก)
  - Branch Stores (สาขาย่อย)
✓ Product Categories for POS
✓ Barcode Support
✓ Receipt Printer Integration
✓ Cash Drawer Integration
✓ Customer Display
```

### 6.2 Payment Methods
```
✓ Cash (เงินสด)
✓ Credit Card (บัตรเครดิต)
✓ Debit Card (บัตรเดบิต)
✓ Bank Transfer (เงินโอน)
✓ PromptPay (พร้อมเพย์)
✓ QR Code Payment
✓ Gift Vouchers
✓ Multiple Payment per Order
```

### 6.3 POS Operations
```
✓ Quick Product Search
✓ Barcode Scanning
✓ Quantity Modification
✓ Price Override (with authorization)
✓ Discount Application
  - Line Discount
  - Global Discount
  - Promotional Discount
✓ Return and Refund
✓ Cash In/Out
```

### 6.4 Inventory Integration
```
✓ Real-time Stock Update
✓ Stock Alert
✓ Multi-location Inventory
✓ Stock Transfer between Locations
```

### 6.5 Thai-specific POS Features
```
✓ Thai Language Receipt
✓ Tax Invoice Printing (ใบกำกับภาษี)
✓ Abbreviated Tax Invoice (อย่างย่อ)
✓ Company Tax ID on Receipt
✓ VAT Summary on Receipt
```

### 6.6 Reporting
```
✓ Daily Sales Report
✓ Cashier Report
✓ Product Sales Analysis
✓ Payment Method Summary
✓ X-Report and Z-Report
```

---

## 7. Integration Requirements

### 7.1 Module Integration
```
CRM → Sales → Accounting → Finance
              ↓
            POS → Accounting
```

| From | To | Data Flow |
|------|-----|-----------|
| CRM | Sales | Lead → Opportunity → Quotation |
| Sales | Accounting | Sales Order → Invoice |
| Sales | Inventory | Sales Order → Delivery |
| POS | Accounting | POS Order → Journal Entry |
| POS | Inventory | POS Sale → Stock Movement |
| Purchase | Accounting | PO → Vendor Bill |

### 7.2 Data Synchronization
```
✓ Real-time Inventory Update
✓ Automatic Invoice Generation
✓ Payment Status Synchronization
✓ Customer Data Sync across Modules
```

---

## 8. User and Security Requirements

### 8.1 User Roles
| Role | Modules | Permissions |
|------|---------|-------------|
| Administrator | All | Full Access |
| Sales Manager | CRM, Sales | View All, Create, Edit, Delete |
| Salesperson | CRM, Sales | Own Records Only |
| Accountant | Accounting, Finance | View All, Create, Edit |
| Finance Manager | Finance, Accounting | View All, Approve |
| Cashier | POS | POS Only |
| Store Manager | POS, Inventory | POS + Reports |

### 8.2 Security Features
```
✓ Record-level Access Control
✓ Field-level Access Control
✓ Approval Workflows
  - Sales Order Approval (if > threshold)
  - Journal Entry Approval
  - Payment Approval
✓ Audit Trail
✓ Session Timeout
```

---

## 9. Reporting and Dashboard Requirements

### 9.1 Executive Dashboard
```
✓ Sales Performance
✓ Revenue vs Target
✓ Outstanding Receivables
✓ Cash Position
✓ Top Products
✓ Top Customers
```

### 9.2 Operational Reports
| Module | Report | Frequency |
|--------|--------|-----------|
| CRM | Lead Conversion Rate | Weekly |
| Sales | Sales by Product | Daily |
| Sales | Sales by Salesperson | Monthly |
| Accounting | Trial Balance | Monthly |
| Accounting | AR Aging | Weekly |
| Finance | Cash Flow | Daily |
| POS | Daily Sales Summary | Daily |
| POS | Inventory Movement | Daily |

---

## 10. Technical Requirements

### 10.1 System Requirements
```
✓ Odoo 19 Community Edition
✓ PostgreSQL 16
✓ Multi-company Support
✓ Multi-currency Support
✓ Thai Language Support
✓ Responsive Web Interface
```

### 10.2 Data Import
```
✓ Opening Balance Import
✓ Customer Import
✓ Vendor Import
✓ Product Import
✓ Chart of Accounts Import
✓ Historical Data Migration
```

### 10.3 Backup and Recovery
```
✓ Automated Daily Backup
✓ Backup Retention Policy
✓ Disaster Recovery Plan
```

---

## 11. Implementation Phases

### Phase 1: Foundation (Week 1-2)
- [ ] Server Setup
- [ ] Odoo Installation
- [ ] Chart of Accounts Configuration
- [ ] Company Profile Setup
- [ ] Tax Configuration

### Phase 2: CRM & Sales (Week 3-4)
- [ ] CRM Configuration
- [ ] Sales Workflow Setup
- [ ] Product Catalog
- [ ] Price Lists
- [ ] Quotation Templates

### Phase 3: Accounting & Finance (Week 5-6)
- [ ] Accounting Configuration
- [ ] Bank Accounts Setup
- [ ] Tax Reports Setup
- [ ] Financial Reports
- [ ] Opening Balance Entry

### Phase 4: POS (Week 7)
- [ ] POS Configuration
- [ ] Payment Methods Setup
- [ ] Receipt Templates
- [ ] Hardware Integration

### Phase 5: Go-Live (Week 8)
- [ ] User Training
- [ ] Data Migration
- [ ] UAT (User Acceptance Testing)
- [ ] Production Cutover

---

## 12. Appendices

### Appendix A: Thai Accounting Terms
| English | Thai |
|---------|------|
| Chart of Accounts | ผังบัญชี |
| General Ledger | บัญชีแยกประเภท |
| Accounts Receivable | ลูกหนี้ |
| Accounts Payable | เจ้าหนี้ |
| Trial Balance | งบทดลอง |
| Balance Sheet | งบดุล |
| Profit & Loss | งบกำไรขาดทุน |
| Withholding Tax | ภาษีหัก ณ ที่จ่าย |
| Tax Invoice | ใบกำกับภาษี |
| Credit Note | ใบลดหนี้ |

### Appendix B: Thai Tax Calendar
| Form | Deadline | Description |
|------|----------|-------------|
| ภ.พ.30 | 15th of following month | VAT Return |
| ภ.ง.ด.1 | 7th of following month | WHT Summary |
| ภ.ง.ด.3 | 7th of following month | WHT Individual |
| ภ.ง.ด.53 | 7th of following month | WHT Corporate |
| ภ.ง.ด.51 | End of August | Half-year Tax |
| ภ.ง.ด.50 | End of May | Annual Tax |

---

*Document Version: 1.0*
*Last Updated: April 2026*
*Compatible with: Odoo 19.0*
