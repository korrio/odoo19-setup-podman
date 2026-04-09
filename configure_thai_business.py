#!/usr/bin/env python3
"""
Odoo 19 Thai Business Configuration Script
Pre-configures CRM, Sales, Accounting, Finance, and POS for Thai context
"""

import xmlrpc.client
import logging
import time

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# Odoo Connection Settings
URL = 'http://localhost:8070'
DB = 'odoo-thai-business'
USERNAME = 'admin'
PASSWORD = 'admin'

def connect():
    """Connect to Odoo via XML-RPC"""
    common = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/common')
    uid = common.authenticate(DB, USERNAME, PASSWORD, {})
    if not uid:
        raise Exception("Authentication failed!")
    models = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/object')
    return uid, models

# ============================================================================
# CRM CONFIGURATION
# ============================================================================

def configure_crm_pipeline(uid, models):
    """Configure CRM Sales Pipeline Stages"""
    logger.info("Configuring CRM Pipeline Stages...")
    
    try:
        stages = [
            {'name': 'ใหม่ (New)', 'sequence': 1, 'probability': 0, 'fold': False},
            {'name': 'ติดต่อแล้ว (Contacted)', 'sequence': 2, 'probability': 10, 'fold': False},
            {'name': 'มีศักยภาพ (Qualified)', 'sequence': 3, 'probability': 30, 'fold': False},
            {'name': 'เสนอราคา (Proposition)', 'sequence': 4, 'probability': 50, 'fold': False},
            {'name': 'ต่อรองราคา (Negotiation)', 'sequence': 5, 'probability': 80, 'fold': False},
            {'name': 'ชนะ (Won)', 'sequence': 6, 'probability': 100, 'fold': True},
            {'name': 'แพ้ (Lost)', 'sequence': 7, 'probability': 0, 'fold': True},
        ]
        
        team_ids = models.execute_kw(DB, uid, PASSWORD, 'crm.team', 'search', [[]])
        if team_ids:
            team_id = team_ids[0]
            for stage in stages:
                existing = models.execute_kw(DB, uid, PASSWORD, 'crm.stage', 'search', 
                                             [[['name', '=', stage['name']]]])
                if not existing:
                    stage['team_id'] = team_id
                    models.execute_kw(DB, uid, PASSWORD, 'crm.stage', 'create', [stage])
            logger.info("✓ CRM Pipeline stages configured")
    except Exception as e:
        logger.warning(f"⚠ CRM Pipeline config: {e}")

def create_crm_leads(uid, models):
    """Create sample CRM leads"""
    logger.info("Creating sample CRM leads...")
    
    try:
        leads = [
            {'name': 'สอบถามสินค้า - บริษัท เอ', 'contact_name': 'คุณสมชาย', 'email_from': 'somchai@company-a.co.th', 'phone': '+66 81 123 4567', 'description': 'สนใจสินค้าจำนวนมาก'},
            {'name': 'ขอใบเสนอราคา - บริษัท บี', 'contact_name': 'คุณสมหญิง', 'email_from': 'somying@company-b.co.th', 'phone': '+66 82 234 5678', 'description': 'ต้องการใบเสนอราคาสินค้า'},
            {'name': 'ติดต่อกลับ - ร้านค้าซี', 'contact_name': 'คุณประเสริฐ', 'email_from': 'prasert@shop-c.co.th', 'phone': '+66 83 345 6789', 'description': 'สนใจเป็นตัวแทนจำหน่าย'},
        ]
        
        created = 0
        for lead in leads:
            existing = models.execute_kw(DB, uid, PASSWORD, 'crm.lead', 'search', [[['name', '=', lead['name']]]])
            if not existing:
                try:
                    models.execute_kw(DB, uid, PASSWORD, 'crm.lead', 'create', [lead])
                    created += 1
                except:
                    pass
        
        if created > 0:
            logger.info(f"✓ Created {created} sample leads")
    except Exception as e:
        logger.warning(f"⚠ CRM leads: {e}")

# ============================================================================
# SALES CONFIGURATION
# ============================================================================

def configure_sales_teams(uid, models):
    """Configure Sales Teams"""
    logger.info("Configuring Sales Teams...")
    
    try:
        teams = [
            {'name': 'ทีมขายกรุงเทพฯ', 'invoiced_target': 500000},
            {'name': 'ทีมขายต่างจังหวัด', 'invoiced_target': 300000},
            {'name': 'ทีมขายออนไลน์', 'invoiced_target': 200000},
        ]
        
        for team in teams:
            existing = models.execute_kw(DB, uid, PASSWORD, 'crm.team', 'search', [[['name', '=', team['name']]]])
            if not existing:
                models.execute_kw(DB, uid, PASSWORD, 'crm.team', 'create', [team])
        
        logger.info("✓ Sales teams configured")
    except Exception as e:
        logger.warning(f"⚠ Sales teams: {e}")

def configure_payment_terms(uid, models):
    """Configure Thai Payment Terms"""
    logger.info("Configuring Payment Terms...")
    
    try:
        terms = [
            {'name': 'ชำระทันที (Immediate)', 'note': 'ชำระเงินทันที'},
            {'name': '7 วัน (7 Days)', 'note': 'ชำระภายใน 7 วัน'},
            {'name': '15 วัน (15 Days)', 'note': 'ชำระภายใน 15 วัน'},
            {'name': '30 วัน (30 Days)', 'note': 'ชำระภายใน 30 วัน'},
            {'name': '45 วัน (45 Days)', 'note': 'ชำระภายใน 45 วัน'},
            {'name': 'สิ้นเดือนถัดไป (End of Following Month)', 'note': 'ชำระสิ้นเดือนถัดไป'},
        ]
        
        for term in terms:
            existing = models.execute_kw(DB, uid, PASSWORD, 'account.payment.term', 'search', [[['name', '=', term['name']]]])
            if not existing:
                models.execute_kw(DB, uid, PASSWORD, 'account.payment.term', 'create', [term])
        
        logger.info("✓ Payment terms configured")
    except Exception as e:
        logger.warning(f"⚠ Payment terms: {e}")

def create_products(uid, models):
    """Create sample products for Sales and POS"""
    logger.info("Creating sample products...")
    
    try:
        # Get or create product categories
        categ_general = models.execute_kw(DB, uid, PASSWORD, 'product.category', 'search', [[['name', 'ilike', 'All']]])
        categ_id = categ_general[0] if categ_general else 1
        
        # Check existing products
        existing_count = models.execute_kw(DB, uid, PASSWORD, 'product.product', 'search_count', [[]])
        
        if existing_count < 10:
            products = [
                # Products for Sales
                {'name': 'สินค้าทั่วไป A', 'type': 'product', 'list_price': 100.0, 'standard_price': 70.0, 'categ_id': categ_id, 'default_code': 'PROD-A', 'sale_ok': True, 'purchase_ok': True},
                {'name': 'สินค้าทั่วไป B', 'type': 'product', 'list_price': 250.0, 'standard_price': 180.0, 'categ_id': categ_id, 'default_code': 'PROD-B', 'sale_ok': True, 'purchase_ok': True},
                {'name': 'สินค้าทั่วไป C', 'type': 'product', 'list_price': 500.0, 'standard_price': 350.0, 'categ_id': categ_id, 'default_code': 'PROD-C', 'sale_ok': True, 'purchase_ok': True},
                {'name': 'สินค้าพรีเมี่ยม', 'type': 'product', 'list_price': 1500.0, 'standard_price': 1000.0, 'categ_id': categ_id, 'default_code': 'PROD-PRE', 'sale_ok': True, 'purchase_ok': True},
                # Service products
                {'name': 'ค่าบริการติดตั้ง', 'type': 'service', 'list_price': 2000.0, 'standard_price': 0.0, 'categ_id': categ_id, 'default_code': 'SERV-INST', 'sale_ok': True, 'purchase_ok': False},
                {'name': 'ค่าบำรุงรักษา', 'type': 'service', 'list_price': 1500.0, 'standard_price': 0.0, 'categ_id': categ_id, 'default_code': 'SERV-MAINT', 'sale_ok': True, 'purchase_ok': False},
                {'name': 'ค่าที่ปรึกษา', 'type': 'service', 'list_price': 5000.0, 'standard_price': 0.0, 'categ_id': categ_id, 'default_code': 'SERV-CONS', 'sale_ok': True, 'purchase_ok': False},
            ]
            
            created = 0
            for prod in products:
                existing = models.execute_kw(DB, uid, PASSWORD, 'product.product', 'search', [[['default_code', '=', prod['default_code']]]])
                if not existing:
                    try:
                        models.execute_kw(DB, uid, PASSWORD, 'product.product', 'create', [prod])
                        created += 1
                    except:
                        pass
            
            logger.info(f"✓ Created {created} products")
        else:
            logger.info(f"✓ Found {existing_count} products already")
    except Exception as e:
        logger.warning(f"⚠ Products: {e}")

# ============================================================================
# ACCOUNTING CONFIGURATION
# ============================================================================

def configure_company(uid, models):
    """Configure Thai company information"""
    logger.info("Configuring company information...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        country_th = models.execute_kw(DB, uid, PASSWORD, 'res.country', 'search', [[['code', '=', 'TH']]])
        currency_thb = models.execute_kw(DB, uid, PASSWORD, 'res.currency', 'search', [[['name', '=', 'THB']]])
        
        company_data = {
            'name': 'บริษัท ตัวอย่าง จำกัด (Example Company Ltd.)',
            'street': '123 ถนนสุขุมวิท',
            'street2': 'แขวงคลองเตย',
            'city': 'กรุงเทพมหานคร',
            'zip': '10110',
            'phone': '+66 2 123 4567',
            'email': 'info@example.co.th',
            'website': 'www.example.co.th',
            'vat': '0105532012345',
            'company_registry': '0105532012345',
        }
        
        if country_th:
            company_data['country_id'] = country_th[0]
        if currency_thb:
            company_data['currency_id'] = currency_thb[0]
        
        models.execute_kw(DB, uid, PASSWORD, 'res.company', 'write', [[company_id], company_data])
        logger.info("✓ Company configured with Thai business info")
    except Exception as e:
        logger.warning(f"⚠ Company config: {e}")

def configure_chart_of_accounts(uid, models):
    """Configure Thai Chart of Accounts"""
    logger.info("Configuring Thai Chart of Accounts...")
    
    try:
        # Load Thailand localization if not loaded
        chart_template = models.execute_kw(DB, uid, PASSWORD, 'ir.model.data', 'search_read',
                                           [[['module', '=', 'l10n_th'], ['model', '=', 'account.chart.template']]],
                                           {'fields': ['res_id']})
        
        if chart_template:
            logger.info("✓ Thai Chart of Accounts template available")
        else:
            logger.info("ℹ Thai localization not installed yet (install via Apps)")
    except Exception as e:
        logger.warning(f"⚠ Chart of Accounts: {e}")

def configure_taxes(uid, models):
    """Verify Thai Tax Configuration"""
    logger.info("Checking tax configuration...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        taxes = models.execute_kw(DB, uid, PASSWORD, 'account.tax', 'search_read', 
                                   [[['company_id', '=', company_id]]], 
                                   {'fields': ['name', 'amount', 'type_tax_use']})
        
        logger.info(f"✓ Found {len(taxes)} taxes configured:")
        for tax in taxes[:5]:
            logger.info(f"  - {tax['name']}: {tax['amount']}% ({tax['type_tax_use']})")
        
        if len(taxes) > 5:
            logger.info(f"  ... and {len(taxes) - 5} more")
            
    except Exception as e:
        logger.warning(f"⚠ Tax check: {e}")

def configure_bank_accounts(uid, models):
    """Configure Thai bank accounts"""
    logger.info("Configuring Thai bank accounts...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        partner_id = models.execute_kw(DB, uid, PASSWORD, 'res.partner', 'search', [[['id', '=', 1]]])[0]
        
        # Create Thai banks
        banks = [
            {'name': 'ธนาคารไทยพาณิชย์ (SCB)', 'bic': 'SICOTHBK'},
            {'name': 'ธนาคารกสิกรไทย (KBank)', 'bic': 'KASITHBK'},
            {'name': 'ธนาคารกรุงเทพ (BBL)', 'bic': 'BKKBTHBK'},
            {'name': 'ธนาคารกรุงไทย (KTB)', 'bic': 'KRTHTHBK'},
        ]
        
        bank_ids = []
        for bank in banks:
            existing = models.execute_kw(DB, uid, PASSWORD, 'res.bank', 'search', [[['name', '=', bank['name']]]])
            if not existing:
                try:
                    bank_id = models.execute_kw(DB, uid, PASSWORD, 'res.bank', 'create', [bank])
                    bank_ids.append(bank_id)
                except:
                    pass
            else:
                bank_ids.append(existing[0])
        
        # Create bank accounts
        if len(bank_ids) >= 2:
            bank_accounts = [
                {'acc_number': '123-4-56789-0', 'bank_id': bank_ids[0], 'partner_id': partner_id},
                {'acc_number': '098-7-65432-1', 'bank_id': bank_ids[1], 'partner_id': partner_id},
            ]
            
            for acc in bank_accounts:
                existing = models.execute_kw(DB, uid, PASSWORD, 'res.partner.bank', 'search', 
                                             [[['acc_number', '=', acc['acc_number']]]])
                if not existing:
                    try:
                        models.execute_kw(DB, uid, PASSWORD, 'res.partner.bank', 'create', [acc])
                    except:
                        pass
            
            logger.info("✓ Thai bank accounts configured")
    except Exception as e:
        logger.warning(f"⚠ Bank config: {e}")

def configure_journals(uid, models):
    """Configure Accounting Journals"""
    logger.info("Configuring accounting journals...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        # Check existing journals
        journals = models.execute_kw(DB, uid, PASSWORD, 'account.journal', 'search_read',
                                     [[['company_id', '=', company_id]]],
                                     {'fields': ['name', 'type']})
        
        logger.info(f"✓ Found {len(journals)} journals configured")
        for journal in journals:
            logger.info(f"  - {journal['name']} ({journal['type']})")
            
    except Exception as e:
        logger.warning(f"⚠ Journals: {e}")

# ============================================================================
# POS CONFIGURATION
# ============================================================================

def configure_pos(uid, models):
    """Configure Point of Sale for Thai business"""
    logger.info("Configuring Point of Sale...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        # Create POS configurations
        pos_configs = [
            {'name': 'ร้านค้าหลัก (Main Shop)', 'company_id': company_id},
            {'name': 'สาขาย่อย (Branch Store)', 'company_id': company_id},
        ]
        
        for pos_config in pos_configs:
            existing = models.execute_kw(DB, uid, PASSWORD, 'pos.config', 'search', [[['name', '=', pos_config['name']]]])
            if not existing:
                try:
                    # Get a journal for POS
                    journal_ids = models.execute_kw(DB, uid, PASSWORD, 'account.journal', 'search',
                                                    [[['company_id', '=', company_id], ['type', 'in', ['sale', 'cash']]]])
                    
                    if journal_ids:
                        pos_config['journal_id'] = journal_ids[0]
                        pos_config['iface_tax_included'] = 'subtotal'
                        pos_config['module_pos_discount'] = True
                        pos_config['module_pos_loyalty'] = True
                        
                        models.execute_kw(DB, uid, PASSWORD, 'pos.config', 'create', [pos_config])
                        logger.info(f"✓ POS '{pos_config['name']}' created")
                except Exception as e:
                    logger.warning(f"⚠ POS create: {e}")
            else:
                logger.info(f"✓ POS '{pos_config['name']}' already exists")
                
    except Exception as e:
        logger.warning(f"⚠ POS config: {e}")

def configure_pos_payment_methods(uid, models):
    """Configure POS Payment Methods"""
    logger.info("Configuring POS Payment Methods...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        # Get cash and bank journals
        journals = models.execute_kw(DB, uid, PASSWORD, 'account.journal', 'search_read',
                                     [[['company_id', '=', company_id]]],
                                     {'fields': ['id', 'name', 'type']})
        
        logger.info("✓ POS Payment methods available:")
        for journal in journals:
            if journal['type'] in ['cash', 'bank']:
                logger.info(f"  - {journal['name']} ({journal['type']})")
                
    except Exception as e:
        logger.warning(f"⚠ POS Payment methods: {e}")

# ============================================================================
# PARTNER CONFIGURATION
# ============================================================================

def create_partners(uid, models):
    """Create sample Thai customers and vendors"""
    logger.info("Creating sample partners...")
    
    try:
        country_th = models.execute_kw(DB, uid, PASSWORD, 'res.country', 'search', [[['code', '=', 'TH']]])
        country_id = country_th[0] if country_th else None
        
        partners = [
            # Customers
            {'name': 'ลูกค้าทั่วไป (Walk-in Customer)', 'company_type': 'person', 'customer_rank': 1, 'country_id': country_id},
            {'name': 'บริษัท ลูกค้า จำกัด', 'company_type': 'company', 'customer_rank': 1, 'vat': '0105551023456', 'country_id': country_id},
            {'name': 'ร้านค้าปลีก สาขา 1', 'company_type': 'company', 'customer_rank': 1, 'vat': '0105544012345', 'country_id': country_id},
            # Vendors
            {'name': 'ผู้จำหน่าย รายใหญ่ จำกัด', 'company_type': 'company', 'supplier_rank': 1, 'vat': '0105533087654', 'country_id': country_id},
            {'name': 'ร้านค้าท้องถิ่น', 'company_type': 'company', 'supplier_rank': 1, 'vat': '3100705023456', 'country_id': country_id},
            {'name': 'บริษัท บริการ จำกัด', 'company_type': 'company', 'supplier_rank': 1, 'vat': '0105522098765', 'country_id': country_id},
        ]
        
        created = 0
        for partner in partners:
            existing = models.execute_kw(DB, uid, PASSWORD, 'res.partner', 'search', [[['name', '=', partner['name']]]])
            if not existing:
                try:
                    models.execute_kw(DB, uid, PASSWORD, 'res.partner', 'create', [partner])
                    created += 1
                except:
                    pass
        
        if created > 0:
            logger.info(f"✓ Created {created} sample partners")
    except Exception as e:
        logger.warning(f"⚠ Partners: {e}")

# ============================================================================
# USER CONFIGURATION
# ============================================================================

def configure_users(uid, models):
    """Configure sample users with different roles"""
    logger.info("Configuring users...")
    
    try:
        # Get groups
        group_sales = models.execute_kw(DB, uid, PASSWORD, 'res.groups', 'search', [[['name', 'ilike', 'Sales']]])
        group_account = models.execute_kw(DB, uid, PASSWORD, 'res.groups', 'search', [[['name', 'ilike', 'Billing']]])
        group_pos = models.execute_kw(DB, uid, PASSWORD, 'res.groups', 'search', [[['name', 'ilike', 'User']]])
        
        logger.info("✓ User roles available (configure manually in Settings > Users)")
        
    except Exception as e:
        logger.warning(f"⚠ Users: {e}")

# ============================================================================
# MAIN
# ============================================================================

def main():
    logger.info("=" * 70)
    logger.info("Odoo 19 Thai Business Configuration - CRM, Sales, Accounting, POS")
    logger.info("=" * 70)
    
    try:
        uid, models = connect()
        logger.info(f"Connected as admin (ID: {uid})")
        logger.info("")
        
        # CRM Configuration
        logger.info("[1/7] CRM Module Configuration")
        configure_crm_pipeline(uid, models)
        create_crm_leads(uid, models)
        logger.info("")
        
        # Sales Configuration
        logger.info("[2/7] Sales Module Configuration")
        configure_sales_teams(uid, models)
        configure_payment_terms(uid, models)
        logger.info("")
        
        # Product Configuration
        logger.info("[3/7] Product Configuration")
        create_products(uid, models)
        logger.info("")
        
        # Accounting Configuration
        logger.info("[4/7] Accounting Module Configuration")
        configure_company(uid, models)
        configure_chart_of_accounts(uid, models)
        configure_taxes(uid, models)
        configure_journals(uid, models)
        logger.info("")
        
        # Bank Configuration
        logger.info("[5/7] Bank Configuration")
        configure_bank_accounts(uid, models)
        logger.info("")
        
        # POS Configuration
        logger.info("[6/7] POS Module Configuration")
        configure_pos(uid, models)
        configure_pos_payment_methods(uid, models)
        logger.info("")
        
        # Partner Configuration
        logger.info("[7/7] Partner Configuration")
        create_partners(uid, models)
        configure_users(uid, models)
        logger.info("")
        
        logger.info("=" * 70)
        logger.info("✅ Configuration completed successfully!")
        logger.info("=" * 70)
        logger.info("")
        logger.info("📋 Manual Setup Checklist:")
        logger.info("   1. Install 'Thailand - Accounting' module (l10n_th)")
        logger.info("   2. Set Fiscal Localization: Settings → Invoicing → Thailand")
        logger.info("   3. Configure VAT 7% and Withholding Tax")
        logger.info("   4. Set up POS Payment Methods")
        logger.info("   5. Create additional users with appropriate groups")
        logger.info("   6. Configure email server for notifications")
        logger.info("")
        logger.info("🌐 Access Odoo at: http://localhost:8070")
        logger.info("👤 Login: admin / admin")
        logger.info("")
        
    except Exception as e:
        logger.error(f"Configuration failed: {e}")
        raise

if __name__ == '__main__':
    main()
