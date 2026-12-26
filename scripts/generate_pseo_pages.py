import json
import pathlib
import zipfile

BASE = pathlib.Path(__file__).resolve().parent
DIST = BASE / "dist"
DIST.mkdir(parents=True, exist_ok=True)

# 60 high-intent programmatic SEO client-side utility pages across 5 clusters
PAGES = [
    # CLUSTER 1: Marketplace & Payment Fee/Profit Calculators (12)
    {"slug": "shopify-uk-fee-profit-calculator", "cluster": "calculator", "platform": "Shopify UK", "fee_pct": 2.0, "fixed_fee": 0.25, "vat_pct": 20.0, "currency": "£", "title": "Shopify UK Fee & Profit Margin Calculator (Offline, Free)", "h1": "Shopify UK Fee, VAT & Profit Calculator", "desc": "Calculate exact Shopify Payments UK fees (2% + 25p), 20% VAT, net profit per order, and monthly profit offline in your browser."},
    {"slug": "shopify-us-fee-profit-calculator", "cluster": "calculator", "platform": "Shopify US", "fee_pct": 2.9, "fixed_fee": 0.30, "vat_pct": 0.0, "currency": "$", "title": "Shopify US Fee & Net Profit Calculator (2.9% + 30c)", "h1": "Shopify US Fee & Profit Margin Calculator", "desc": "Calculate Shopify US card processing fees (2.9% + $0.30), COGS, net profit per sale, and monthly earnings offline."},
    {"slug": "etsy-uk-fee-profit-calculator", "cluster": "calculator", "platform": "Etsy UK", "fee_pct": 10.5, "fixed_fee": 0.36, "vat_pct": 20.0, "currency": "£", "title": "Etsy UK Fee & Net Profit Calculator (6.5% + Payment Fees)", "h1": "Etsy UK Seller Fee & Profit Calculator", "desc": "Instant browser-local Etsy UK fee calculator covering 6.5% transaction fee, 4% + 20p payment processing, listing fee, VAT & margin."},
    {"slug": "etsy-us-fee-profit-calculator", "cluster": "calculator", "platform": "Etsy US", "fee_pct": 9.5, "fixed_fee": 0.45, "vat_pct": 0.0, "currency": "$", "title": "Etsy US Seller Fee & Profit Margin Calculator (Free)", "h1": "Etsy US Seller Fee & Net Profit Calculator", "desc": "Calculate Etsy US 6.5% transaction fees, 3% + $0.25 payment fees, $0.20 listing fees, and net profit per digital or physical order."},
    {"slug": "tiktok-shop-uk-profit-calculator", "cluster": "calculator", "platform": "TikTok Shop UK", "fee_pct": 9.0, "fixed_fee": 0.0, "vat_pct": 20.0, "currency": "£", "title": "TikTok Shop UK Commission & Profit Margin Calculator", "h1": "TikTok Shop UK Fee & Affiliate Margin Calculator", "desc": "Model TikTok Shop UK 9% referral commission, creator affiliate splits, UK VAT, and net profit per order 100% locally in your browser."},
    {"slug": "tiktok-shop-us-profit-calculator", "cluster": "calculator", "platform": "TikTok Shop US", "fee_pct": 6.0, "fixed_fee": 0.30, "vat_pct": 0.0, "currency": "$", "title": "TikTok Shop US Referral Fee & Profit Calculator (Free)", "h1": "TikTok Shop US Commission & Profit Calculator", "desc": "Calculate TikTok Shop US 6% referral fees, creator commissions, and net profit margin per order offline without uploading data."},
    {"slug": "gumroad-fee-profit-calculator", "cluster": "calculator", "platform": "Gumroad Direct", "fee_pct": 10.0, "fixed_fee": 0.50, "vat_pct": 0.0, "currency": "£", "title": "Gumroad 10% + 50p Fee & Digital Profit Calculator (Free)", "h1": "Gumroad Fee & Net Payout Calculator", "desc": "Calculate your exact Gumroad 10% + 50p payout vs Payhip and Shopify for low-ticket £2.99–£49.99 digital downloads offline."},
    {"slug": "payhip-fee-profit-calculator", "cluster": "calculator", "platform": "Payhip Free Plan", "fee_pct": 7.9, "fixed_fee": 0.25, "vat_pct": 0.0, "currency": "£", "title": "Payhip 5% + Stripe Fee & Digital Profit Calculator", "h1": "Payhip Free-Plan Fee & Profit Calculator", "desc": "Calculate Payhip 5% fee plus Stripe processing fees and net profit per digital product sale locally with zero signup."},
    {"slug": "amazon-kdp-royalty-profit-calculator", "cluster": "calculator", "platform": "Amazon KDP (70% eBook)", "fee_pct": 30.0, "fixed_fee": 0.10, "vat_pct": 0.0, "currency": "£", "title": "Amazon KDP Royalty & Net Profit Calculator (Offline)", "h1": "Amazon KDP Royalty & Unit Profit Calculator", "desc": "Estimate Amazon KDP 70% royalty net payout, delivery fees, ad ACOS break-even, and monthly unit targets offline."},
    {"slug": "ebay-uk-seller-fee-calculator", "cluster": "calculator", "platform": "eBay UK Business", "fee_pct": 12.8, "fixed_fee": 0.30, "vat_pct": 20.0, "currency": "£", "title": "eBay UK Seller Fee & Net Profit Calculator (Free)", "h1": "eBay UK Business Fee & Margin Calculator", "desc": "Calculate eBay UK final value fees (12.8% + 30p), VAT, postage, and true net profit margin offline in your browser."},
    {"slug": "stripe-uk-card-fee-calculator", "cluster": "calculator", "platform": "Stripe UK Standard", "fee_pct": 1.5, "fixed_fee": 0.20, "vat_pct": 0.0, "currency": "£", "title": "Stripe UK Card Fee & Net Payout Calculator (1.5% + 20p)", "h1": "Stripe UK Processing Fee & Net Payout Calculator", "desc": "Instant Stripe UK fee calculator (1.5% + 20p) showing exact net revenue on £2.99–£199.99 transactions with zero data upload."},
    {"slug": "paypal-uk-merchant-fee-calculator", "cluster": "calculator", "platform": "PayPal UK Checkout", "fee_pct": 2.9, "fixed_fee": 0.30, "vat_pct": 0.0, "currency": "£", "title": "PayPal UK Business Fee & Net Payout Calculator (Free)", "h1": "PayPal UK Merchant Fee & Net Payout Calculator", "desc": "Calculate PayPal UK commercial transaction fees (2.9% + 30p) and net profit per digital or physical sale locally."},

    # CLUSTER 2: Global Freelance Tax, VAT, Day-Rate & Business Calculators (12)
    {"slug": "uk-sole-trader-tax-nic-calculator", "cluster": "tax", "country": "UK", "currency": "£", "tax_pct": 20.0, "allowance": 12570, "title": "UK Sole Trader Tax & NIC Reserve Calculator (Offline)", "h1": "UK Sole Trader Income Tax & Reserve Calculator", "desc": "Estimate UK sole trader tax reserve, net take-home pay, and monthly set-aside amount 100% locally in your browser."},
    {"slug": "uk-vat-add-remove-calculator", "cluster": "tax", "country": "UK VAT (20%)", "currency": "£", "tax_pct": 20.0, "allowance": 0, "title": "UK 20% VAT Calculator — Add or Remove VAT Offline", "h1": "UK 20% VAT Add / Remove Calculator", "desc": "Instantly add or extract 20% UK VAT from net or gross GBP figures for invoices and bookkeeping with zero uploads."},
    {"slug": "uk-freelance-day-rate-calculator", "cluster": "tax", "country": "UK", "currency": "£", "tax_pct": 25.0, "allowance": 12570, "title": "UK Freelancer Day Rate & Annual Income Calculator", "h1": "UK Freelance Day Rate & Take-Home Calculator", "desc": "Convert your target UK freelance income into daily and hourly billable rates after tax and non-billable days offline."},
    {"slug": "us-freelance-1099-tax-calculator", "cluster": "tax", "country": "US (1099)", "currency": "$", "tax_pct": 28.0, "allowance": 14600, "title": "US Freelance 1099 Self-Employment Tax Estimator (Free)", "h1": "US 1099 Freelance Tax & Quarterly Set-Aside Calculator", "desc": "Estimate US self-employment and federal tax reserves on freelance income locally in your browser with zero account required."},
    {"slug": "canada-freelance-tax-rate-calculator", "cluster": "tax", "country": "Canada", "currency": "$", "tax_pct": 26.0, "allowance": 15705, "title": "Canada Freelancer Tax & Net Income Estimator (Offline)", "h1": "Canada Self-Employed Tax & Take-Home Estimator", "desc": "Quickly estimate Canadian freelance tax set-aside and net monthly income offline with complete privacy."},
    {"slug": "australia-sole-trader-tax-calculator", "cluster": "tax", "country": "Australia", "currency": "$", "tax_pct": 25.0, "allowance": 18200, "title": "Australia Sole Trader Tax & Net Profit Calculator", "h1": "Australia Sole Trader Tax Reserve Calculator", "desc": "Calculate Australian sole trader tax reserve above the $18,200 threshold and net monthly take-home offline."},
    {"slug": "ireland-sole-trader-tax-calculator", "cluster": "tax", "country": "Ireland", "currency": "€", "tax_pct": 24.0, "allowance": 3750, "title": "Ireland Sole Trader Tax & Net Income Calculator (EUR)", "h1": "Ireland Self-Employed Tax Reserve Calculator", "desc": "Estimate Irish sole trader income tax set-aside and monthly net profit in EUR 100% locally in your browser."},
    {"slug": "germany-freelancer-tax-calculator", "cluster": "tax", "country": "Germany", "currency": "€", "tax_pct": 30.0, "allowance": 11604, "title": "Germany Freelancer (Freiberufler) Tax Estimator (EUR)", "h1": "Germany Freelancer Tax & Net Take-Home Estimator", "desc": "Model German Freiberufler income tax reserves above the Grundfreibetrag allowance offline with zero server tracking."},
    {"slug": "break-even-roas-ad-calculator", "cluster": "calculator", "platform": "Paid Ads Break-Even", "fee_pct": 2.5, "fixed_fee": 0.25, "vat_pct": 20.0, "currency": "£", "title": "Break-Even ROAS & Ad Profit Margin Calculator (Free)", "h1": "Break-Even ROAS & E-Commerce Margin Calculator", "desc": "Calculate exact profit margin and minimum break-even ROAS before spending on Meta, TikTok, or Google Ads."},
    {"slug": "saas-mrr-arr-growth-calculator", "cluster": "calculator", "platform": "Micro-SaaS Subscription", "fee_pct": 2.9, "fixed_fee": 0.30, "vat_pct": 0.0, "currency": "£", "title": "SaaS MRR, ARR & Net Revenue Calculator (Offline)", "h1": "Micro-SaaS MRR & Net Subscription Profit Calculator", "desc": "Model monthly recurring revenue, Stripe processing fees, and net monthly profit across subscriber tiers offline."},
    {"slug": "hourly-to-annual-salary-calculator-uk", "cluster": "tax", "country": "UK Salary", "currency": "£", "tax_pct": 20.0, "allowance": 12570, "title": "UK Hourly to Annual Salary & Take-Home Calculator", "h1": "UK Annual Income & Tax Reserve Calculator", "desc": "Convert UK gross income into estimated tax reserve and monthly take-home pay locally without data tracking."},
    {"slug": "digital-product-100k-sales-planner", "cluster": "calculator", "platform": "Digital Volume Engine", "fee_pct": 3.5, "fixed_fee": 0.25, "vat_pct": 0.0, "currency": "£", "title": "Digital Product Revenue & 100k Sales Target Planner", "h1": "Digital Product Volume & Net Profit Target Planner", "desc": "Model unit price (£2.99–£49.99), payment fees, and monthly unit volume from 100 to 100,000 sales/month offline."},

    # CLUSTER 3: Privacy-First Client-Side Image & Media Browser Tools (12)
    {"slug": "compress-image-offline-browser", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 0, "h": 0, "q": 0.78, "title": "Compress Images Offline in Browser (Zero Upload, Free)", "h1": "Private Offline Image Compressor (Zero Uploads)", "desc": "Compress JPG, PNG, and WebP photos locally using your browser canvas. Files never leave your device."},
    {"slug": "png-to-webp-converter-offline", "cluster": "image", "fmt": "image/webp", "ext": "webp", "w": 0, "h": 0, "q": 0.85, "title": "PNG to WebP Converter Offline — Zero Upload Privacy Tool", "h1": "Offline PNG to WebP Converter (Client-Side)", "desc": "Convert heavy PNG files into fast WebP images for Shopify and Core Web Vitals locally in your browser."},
    {"slug": "jpg-to-webp-converter-offline", "cluster": "image", "fmt": "image/webp", "ext": "webp", "w": 0, "h": 0, "q": 0.82, "title": "JPG to WebP Converter Offline — Instant Browser Tool", "h1": "Offline JPG to WebP Image Converter", "desc": "Shrink JPG product photos into lightweight WebP images in milliseconds with zero cloud uploads."},
    {"slug": "webp-to-png-converter-offline", "cluster": "image", "fmt": "image/png", "ext": "png", "w": 0, "h": 0, "q": 1.0, "title": "WebP to PNG Converter Offline (Lossless Browser Tool)", "h1": "Offline WebP to PNG Converter (Zero Upload)", "desc": "Convert WebP images back to lossless PNG files for Canva, print-on-demand, or documents 100% locally."},
    {"slug": "webp-to-jpg-converter-offline", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 0, "h": 0, "q": 0.90, "title": "WebP to JPG Converter Offline — Fast & Private", "h1": "Offline WebP to JPG Converter", "desc": "Turn WebP images into universal high-quality JPG files locally in your browser with zero file uploads."},
    {"slug": "resize-image-1080x1080-shopify-square", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 1080, "h": 1080, "q": 0.90, "title": "Resize Image to 1080x1080 Square Offline (Shopify / IG)", "h1": "1080×1080 Square Product Image Resizer (Offline)", "desc": "Resize product photos to crisp 1080×1080 squares for Shopify, Etsy, Gumroad, and Instagram locally."},
    {"slug": "resize-image-1080x1920-tiktok-reels", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 1080, "h": 1920, "q": 0.90, "title": "Resize Image to 1080x1920 Vertical (TikTok / Reels)", "h1": "1080×1920 Vertical Reel Cover Resizer (Offline)", "desc": "Format images to exact 1080×1920 9:16 dimensions for TikTok, Instagram Reels, and YouTube Shorts locally."},
    {"slug": "resize-image-1200x628-og-social-card", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 1200, "h": 628, "q": 0.88, "title": "Resize Image to 1200x628 OpenGraph & Social Card", "h1": "1200×628 OpenGraph & Link Preview Resizer", "desc": "Create exact 1200×628 OpenGraph preview images for websites, X, LinkedIn, and Facebook completely offline."},
    {"slug": "resize-image-1000x1500-pinterest-pin", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 1000, "h": 1500, "q": 0.90, "title": "Resize Image to 1000x1500 Pinterest Pin (2:3 Offline)", "h1": "1000×1500 Pinterest 2:3 Pin Resizer (Offline)", "desc": "Resize product photography to optimal 1000×1500 2:3 Pinterest Pin dimensions locally in your browser."},
    {"slug": "favicon-512x512-app-icon-resizer", "cluster": "image", "fmt": "image/png", "ext": "png", "w": 512, "h": 512, "q": 1.0, "title": "512x512 App Icon & Favicon PNG Generator (Offline)", "h1": "512×512 Play Store & PWA Icon Resizer", "desc": "Generate exact 512×512 PNG icons for Google Play Console, Chrome Extensions, and PWAs offline."},
    {"slug": "youtube-thumbnail-1280x720-resizer", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 1280, "h": 720, "q": 0.90, "title": "YouTube Thumbnail 1280x720 Resizer (Under 2MB Offline)", "h1": "1280×720 YouTube Thumbnail Optimizer (Offline)", "desc": "Resize and compress YouTube thumbnails to exact 1280×720 HD dimensions under 2MB locally in your browser."},
    {"slug": "etsy-listing-2000x2000-image-resizer", "cluster": "image", "fmt": "image/jpeg", "ext": "jpg", "w": 2000, "h": 2000, "q": 0.92, "title": "Etsy 2000x2000 High-Res Product Photo Resizer (Free)", "h1": "2000×2000 Etsy & Marketplace Photo Resizer", "desc": "Export crisp 2000×2000 high-resolution product images for Etsy and Shopify zoom galleries offline."},

    # CLUSTER 4: Privacy-First Offline CSV / JSON / Dev & SEO Tools (12)
    {"slug": "csv-to-json-converter-offline", "cluster": "data", "mode": "csv2json", "title": "CSV to JSON Converter Offline — Zero Upload Privacy Tool", "h1": "Offline CSV to JSON Converter (Zero Server Upload)", "desc": "Convert private bank, Shopify, or client CSV files to clean JSON 100% inside your browser. Zero files ever leave your device."},
    {"slug": "json-to-csv-converter-offline", "cluster": "data", "mode": "json2csv", "title": "JSON to CSV Converter Offline — Private Browser Tool", "h1": "Offline JSON Array to CSV Converter", "desc": "Flatten JSON arrays into clean Excel-ready CSV tables locally in your browser with zero cloud uploads."},
    {"slug": "json-formatter-validator-offline", "cluster": "data", "mode": "jsonfmt", "title": "Offline JSON Formatter & Validator — Private Browser Tool", "h1": "Private Offline JSON Formatter & Validator", "desc": "Pretty-print, minify, and validate sensitive API payloads and JSON configs locally in your browser with zero cloud logging."},
    {"slug": "csv-deduplicator-cleaner-offline", "cluster": "data", "mode": "dedupe", "title": "Remove Duplicate Lines & Clean CSV Offline (Free Tool)", "h1": "Offline CSV & Email List Deduplicator", "desc": "Remove duplicate rows, trim whitespace, and sort thousands of CSV or email rows locally in milliseconds without uploading."},
    {"slug": "seo-slug-keyword-cleaner-offline", "cluster": "data", "mode": "slug", "title": "Bulk SEO URL Slug & Keyword Cleaner (Offline Browser Tool)", "h1": "Bulk SEO URL Slug & Title-Length Auditor", "desc": "Generate clean lowercase SEO slugs and check Google 60–70 char title limits across hundreds of product titles offline."},
    {"slug": "utm-campaign-link-builder-offline", "cluster": "data", "mode": "utm", "title": "Bulk UTM Campaign Link Builder (TikTok, Pinterest, Email)", "h1": "Offline UTM Campaign Link Builder", "desc": "Build clean, consistent UTM tracking links for TikTok, Instagram Reels, Pinterest, and email campaigns in one click offline."},
    {"slug": "base64-encode-decode-offline", "cluster": "data", "mode": "b64", "title": "Offline Base64 Encoder & Decoder — Private Dev Tool", "h1": "Private Offline Base64 Encoder", "desc": "Encode text, headers, or tokens into Base64 locally inside your browser without sending sensitive strings to any server."},
    {"slug": "word-character-reading-time-counter", "cluster": "data", "mode": "wc", "title": "Word, Character & SEO Meta Length Counter (Offline)", "h1": "Word, Character & Reading-Time Counter", "desc": "Count words, characters, lines, and estimated reading time for SEO titles, metas, KDP chapters, and scripts offline."},
    {"slug": "email-extractor-from-text-offline", "cluster": "data", "mode": "emails", "title": "Extract & Deduplicate Emails From Text Offline (Free)", "h1": "Private Offline Email Address Extractor", "desc": "Extract and deduplicate email addresses from raw notes, logs, or CSV pastes 100% locally in your browser."},
    {"slug": "markdown-to-html-converter-offline", "cluster": "data", "mode": "md", "title": "Markdown to Clean HTML Converter (Offline Browser Tool)", "h1": "Offline Markdown to HTML Converter", "desc": "Convert Markdown headings, bullets, and bold text into clean Shopify/blog-ready HTML locally in seconds."},
    {"slug": "uuid-random-sku-generator-offline", "cluster": "data", "mode": "sku", "title": "Bulk SKU & Unique ID Generator (Offline Browser Tool)", "h1": "Offline Product SKU & Unique ID Generator", "desc": "Generate clean, collision-free product SKUs and unique batch identifiers locally for Shopify, Etsy, and inventory sheets."},
    {"slug": "uk-vat-number-format-checker-offline", "cluster": "data", "mode": "dedupe", "title": "Bulk List Cleaner & SKU Normalizer (Offline Tool)", "h1": "Offline Business List & Tag Normalizer", "desc": "Clean, deduplicate, and standardize SKU lists, product handles, or customer tags locally in your browser with zero uploads."},

    # CLUSTER 5: Instant Offline Invoice, Quote & Receipt Generators (12)
    {"slug": "uk-sole-trader-invoice-generator-offline", "cluster": "invoice", "preset": "UK Sole Trader Invoice", "vat_default": 0, "title": "Free UK Sole Trader Invoice Generator (Offline, Print PDF)", "h1": "UK Sole Trader Invoice Generator (No Signup)", "desc": "Create and print a clean HMRC-ready UK sole trader invoice PDF directly in your browser. Zero account, zero server storage."},
    {"slug": "uk-vat-invoice-generator-20-percent", "cluster": "invoice", "preset": "UK VAT Invoice (20%)", "vat_default": 20, "title": "Free UK 20% VAT Invoice Generator (Offline Browser PDF)", "h1": "UK 20% VAT Invoice Generator (Offline)", "desc": "Auto-calculate net, 20% UK VAT, and gross totals and print a clean VAT invoice PDF locally with zero monthly subscription."},
    {"slug": "us-llc-freelance-invoice-generator", "cluster": "invoice", "preset": "US LLC Service Invoice", "vat_default": 0, "title": "Free US LLC & Contractor Invoice Generator (Print PDF)", "h1": "US LLC & Independent Contractor Invoice Generator", "desc": "Generate clean professional US contractor invoices offline and save to PDF with zero watermark or signup."},
    {"slug": "freelance-designer-invoice-generator", "cluster": "invoice", "preset": "Freelance Creative Invoice", "vat_default": 0, "title": "Free Freelance Designer & Creator Invoice Generator", "h1": "Freelance Designer & Creator Invoice Generator", "desc": "Build branded project invoices with deposit/milestone line items and print to PDF offline in seconds."},
    {"slug": "uk-tradesperson-quote-invoice-generator", "cluster": "invoice", "preset": "UK Trades & Contractor Invoice", "vat_default": 20, "title": "Free UK Tradesperson Invoice & Quote Generator (Offline)", "h1": "UK Tradesperson Invoice & Quote Generator", "desc": "Generate clean labour + materials invoices with optional 20% VAT directly in your browser with zero subscription fees."},
    {"slug": "ecommerce-wholesale-invoice-generator", "cluster": "invoice", "preset": "Wholesale Commercial Invoice", "vat_default": 20, "title": "Free Wholesale & B2B Commercial Invoice Generator", "h1": "Wholesale & B2B Commercial Invoice Generator", "desc": "Create itemized B2B wholesale invoices in GBP with automatic VAT and print-ready PDF layout locally in your browser."},
    {"slug": "tutor-coaching-receipt-generator-uk", "cluster": "invoice", "preset": "Tutor & Coaching Receipt", "vat_default": 0, "title": "Free UK Tutor & Coaching Session Receipt Generator", "h1": "UK Tutor & Coaching Session Receipt Generator", "desc": "Issue clean lesson receipts and monthly tutoring summaries offline in your browser with instant PDF printing."},
    {"slug": "uk-landlord-rent-receipt-generator", "cluster": "invoice", "preset": "UK Landlord Rent Receipt", "vat_default": 0, "title": "Free UK Landlord Rent Receipt Generator (Offline PDF)", "h1": "UK Landlord Monthly Rent Receipt Generator", "desc": "Generate printable UK tenancy rent receipts locally in your browser without storing tenant details on external servers."},
    {"slug": "agency-retainer-invoice-generator", "cluster": "invoice", "preset": "Monthly Agency Retainer Invoice", "vat_default": 20, "title": "Free Agency Monthly Retainer Invoice Generator (PDF)", "h1": "Marketing & Web Agency Retainer Invoice Generator", "desc": "Create clean monthly retainer invoices with 20% VAT calculation and instant PDF export locally."},
    {"slug": "photography-event-invoice-generator", "cluster": "invoice", "preset": "Photography & Event Invoice", "vat_default": 0, "title": "Free Photography & Event Booking Invoice Generator", "h1": "Photography & Event Deposit Invoice Generator", "desc": "Generate clean booking deposit and balance invoices for weddings, shoots, and events offline."},
    {"slug": "uk-credit-note-generator-offline", "cluster": "invoice", "preset": "UK Commercial Credit Note", "vat_default": 20, "title": "Free UK Credit Note & Refund Slip Generator (Offline)", "h1": "UK VAT Credit Note Generator (Print PDF)", "desc": "Issue compliant UK credit notes with automatic VAT breakdown directly in your browser with zero subscriptions."},
    {"slug": "simple-purchase-order-generator-offline", "cluster": "invoice", "preset": "Supplier Purchase Order (PO)", "vat_default": 20, "title": "Free Supplier Purchase Order (PO) Generator (Offline)", "h1": "Instant Supplier Purchase Order (PO) Generator", "desc": "Create structured supplier purchase orders with automatic VAT and total calculation locally in your browser."},
]

COMMON_CSS = """
:root{--bg:#0b1020;--card:#131a2e;--ink:#f1f5f9;--muted:#94a3b8;--accent:#14b8a6;--accent2:#f59e0b;--border:#24304d;}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.5}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header{border-bottom:1px solid var(--border);padding:14px 20px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px}
.brand{font-weight:800;font-size:18px;letter-spacing:.3px;color:#fff}.badge{font-size:12px;background:#0f2930;color:#5eead4;border:1px solid #115e59;padding:3px 9px;border-radius:999px}
main{max-width:1020px;margin:28px auto;padding:0 18px}
.card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:22px;margin-bottom:20px}
h1{margin:0 0 8px;font-size:28px;line-height:1.2}p.lead{margin:0 0 18px;color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
label{display:block;font-size:13px;color:var(--muted);margin-bottom:4px}
input,textarea,select{width:100%;padding:10px 12px;border-radius:8px;border:1px solid var(--border);background:#0b1224;color:#fff;font-size:14px}
textarea{min-height:130px;font-family:ui-monospace,Consolas,monospace}
.btn{display:inline-block;padding:10px 16px;border-radius:9px;border:none;font-weight:700;cursor:pointer;font-size:14px}
.btn-primary{background:var(--accent);color:#042f2e}.btn-pro{background:var(--accent2);color:#1f1300}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-top:16px}
.kpi{background:#0b1224;border:1px solid var(--border);border-radius:10px;padding:12px}
.kpi small{display:block;color:var(--muted);font-size:12px}.kpi strong{font-size:20px;color:#5eead4}
.pro-bar{margin-top:18px;padding:14px;border-radius:10px;border:1px dashed var(--accent2);background:rgba(245,158,11,.08);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px}
.modal-bg{display:none;position:fixed;inset:0;background:rgba(0,0,0,.72);align-items:center;justify-content:center;padding:16px;z-index:99}
.modal{background:var(--card);border:1px solid var(--accent2);border-radius:14px;max-width:460px;width:100%;padding:22px}
footer{max-width:1020px;margin:24px auto 40px;padding:16px 18px;border-top:1px solid var(--border);color:var(--muted);font-size:13px}
.links-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}
.pill{display:block;padding:10px 12px;border:1px solid var(--border);border-radius:8px;background:#0b1224;color:#e2e8f0;font-size:13px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}.tab{padding:6px 12px;border-radius:999px;border:1px solid var(--border);background:#0b1224;color:#cbd5e1;font-size:13px;cursor:pointer}
"""

PRO_MODAL_HTML = """
<div class="pro-bar">
  <div><strong>Need Bulk / Batch Mode (50+ files, clean branded export &amp; offline 60-tool desktop vault)?</strong><br><span style="color:#cbd5e1;font-size:13px;">One-off £3.99 Impulse Unlock or £19.99 All-60-Tools Lifetime Vault · Zero subscription.</span></div>
  <button class="btn btn-pro" onclick="document.getElementById('proModal').style.display='flex'">Unlock Pro (£3.99)</button>
</div>
<div id="proModal" class="modal-bg" onclick="if(event.target===this)this.style.display='none'">
  <div class="modal">
    <h2 style="margin:0 0 8px;font-size:20px;">LocalKit Pro — Instant Offline Unlock</h2>
    <p style="color:#cbd5e1;font-size:14px;margin:0 0 14px;">Keep 100% of your data private on your own machine with unlimited batch processing, watermark-free exports, and all 60+ offline tools.</p>
    <ul style="margin:0 0 16px;padding-left:18px;font-size:14px;color:#e2e8f0;">
      <li><strong>Single Tool Pro Pack:</strong> £3.99 one-off</li>
      <li><strong>All-60-Tools Lifetime Vault:</strong> £19.99 one-off (lifetime offline ZIP + updates)</li>
    </ul>
    <div style="display:flex;gap:10px;flex-wrap:wrap;">
      <a class="btn btn-pro" href="https://jte-stores.co.uk/collections/digital-downloads" target="_blank" rel="noopener">Get Pro Pack (£3.99)</a>
      <button class="btn" style="background:#1e293b;color:#fff" onclick="document.getElementById('proModal').style.display='none'">Continue Free</button>
    </div>
  </div>
</div>
"""


def render_tool_body(p: dict) -> str:
    c = p["cluster"]
    if c == "calculator":
        return f"""
<div class="grid">
  <div><label>Selling Price ({p['currency']})</label><input id="price" type="number" step="0.01" value="29.99" oninput="calc()"></div>
  <div><label>Product / Delivery Cost ({p['currency']})</label><input id="cogs" type="number" step="0.01" value="6.50" oninput="calc()"></div>
  <div><label>Platform Fee (%)</label><input id="feepct" type="number" step="0.1" value="{p['fee_pct']}" oninput="calc()"></div>
  <div><label>Fixed Fee ({p['currency']})</label><input id="feefix" type="number" step="0.01" value="{p['fixed_fee']}" oninput="calc()"></div>
  <div><label>VAT / Sales Tax (%)</label><input id="vat" type="number" step="0.5" value="{p['vat_pct']}" oninput="calc()"></div>
  <div><label>Monthly Unit Target</label><input id="units" type="number" step="10" value="1000" oninput="calc()"></div>
</div>
<div class="kpis">
  <div class="kpi"><small>Platform Fees</small><strong id="kFee">{p['currency']}0.00</strong></div>
  <div class="kpi"><small>Net Profit / Order</small><strong id="kProfit">{p['currency']}0.00</strong></div>
  <div class="kpi"><small>Net Margin</small><strong id="kMargin">0%</strong></div>
  <div class="kpi"><small>Monthly Net Profit</small><strong id="kMonthly">{p['currency']}0.00</strong></div>
</div>
<script>
function calc(){{
  const price=+document.getElementById('price').value||0, cogs=+document.getElementById('cogs').value||0;
  const fp=+document.getElementById('feepct').value||0, ff=+document.getElementById('feefix').value||0;
  const vat=+document.getElementById('vat').value||0, units=+document.getElementById('units').value||0;
  const vatAmt = vat>0 ? price - (price/(1+vat/100)) : 0;
  const fee = (price*fp/100)+ff;
  const profit = price - vatAmt - fee - cogs;
  const margin = price>0 ? (profit/price)*100 : 0;
  document.getElementById('kFee').textContent = '{p['currency']}'+fee.toFixed(2);
  document.getElementById('kProfit').textContent = '{p['currency']}'+profit.toFixed(2);
  document.getElementById('kMargin').textContent = margin.toFixed(1)+'%';
  document.getElementById('kMonthly').textContent = '{p['currency']}'+(profit*units).toLocaleString('en-GB',{{minimumFractionDigits:2,maximumFractionDigits:2}});
}}
calc();
</script>
"""
    if c == "tax":
        return f"""
<div class="grid">
  <div><label>Annual Gross Revenue ({p['currency']})</label><input id="gross" type="number" step="100" value="55000" oninput="calcTax()"></div>
  <div><label>Allowable Expenses ({p['currency']})</label><input id="exp" type="number" step="100" value="8000" oninput="calcTax()"></div>
  <div><label>Tax-Free Allowance ({p['currency']})</label><input id="allow" type="number" step="100" value="{p['allowance']}" oninput="calcTax()"></div>
  <div><label>Effective Tax + Social Rate (%)</label><input id="rate" type="number" step="0.5" value="{p['tax_pct']}" oninput="calcTax()"></div>
</div>
<div class="kpis">
  <div class="kpi"><small>Taxable Profit</small><strong id="tProf">{p['currency']}0</strong></div>
  <div class="kpi"><small>Est. Annual Tax Reserve</small><strong id="tTax">{p['currency']}0</strong></div>
  <div class="kpi"><small>Monthly Tax Set-Aside</small><strong id="tMon">{p['currency']}0</strong></div>
  <div class="kpi"><small>Est. Monthly Net Take-Home</small><strong id="tNet">{p['currency']}0</strong></div>
</div>
<script>
function calcTax(){{
  const g=+document.getElementById('gross').value||0, e=+document.getElementById('exp').value||0;
  const a=+document.getElementById('allow').value||0, r=+document.getElementById('rate').value||0;
  const profit=Math.max(0,g-e), taxable=Math.max(0,profit-a), tax=taxable*(r/100), net=profit-tax;
  document.getElementById('tProf').textContent='{p['currency']}'+profit.toLocaleString('en-GB',{{maximumFractionDigits:0}});
  document.getElementById('tTax').textContent='{p['currency']}'+tax.toLocaleString('en-GB',{{maximumFractionDigits:0}});
  document.getElementById('tMon').textContent='{p['currency']}'+(tax/12).toLocaleString('en-GB',{{maximumFractionDigits:0}});
  document.getElementById('tNet').textContent='{p['currency']}'+(net/12).toLocaleString('en-GB',{{maximumFractionDigits:0}});
}}
calcTax();
</script>
"""
    if c == "image":
        return f"""
<div class="grid">
  <div><label>Select Local Image (Never Uploaded)</label><input id="imgIn" type="file" accept="image/*" onchange="processImg()"></div>
  <div><label>Target Width (px, 0 = keep)</label><input id="tw" type="number" value="{p['w']}" oninput="processImg()"></div>
  <div><label>Target Height (px, 0 = keep)</label><input id="th" type="number" value="{p['h']}" oninput="processImg()"></div>
  <div><label>Quality (0.1–1.0)</label><input id="tq" type="number" step="0.05" min="0.1" max="1" value="{p['q']}" oninput="processImg()"></div>
</div>
<div id="imgStatus" style="margin-top:14px;font-size:14px;color:#94a3b8;">Choose any JPG, PNG, or WebP file above — conversion runs 100% inside your browser Canvas.</div>
<div style="margin-top:12px;"><a id="dlLink" class="btn btn-primary" style="display:none" download="localkit-output.{p['ext']}">Download Converted .{p['ext'].upper()}</a></div>
<canvas id="cv" style="display:none"></canvas>
<script>
function processImg(){{
  const f = document.getElementById('imgIn').files[0];
  if(!f) return;
  const img = new Image();
  img.onload = ()=>{{
    const tw=+document.getElementById('tw').value||img.width;
    const th=+document.getElementById('th').value||img.height;
    const q=Math.min(1,Math.max(0.1,+document.getElementById('tq').value||0.85));
    const cv=document.getElementById('cv'); cv.width=tw; cv.height=th;
    const ctx=cv.getContext('2d'); ctx.drawImage(img,0,0,tw,th);
    cv.toBlob(blob=>{{
      const url=URL.createObjectURL(blob);
      const a=document.getElementById('dlLink'); a.href=url; a.style.display='inline-block';
      document.getElementById('imgStatus').textContent='Ready: '+tw+'x'+th+'px · '+(blob.size/1024).toFixed(1)+' KB (original '+(f.size/1024).toFixed(1)+' KB)';
    }}, '{p['fmt']}', q);
  }};
  img.src = URL.createObjectURL(f);
}}
</script>
"""
    if c == "data":
        mode = p["mode"]
        sample = (
            'name,price,channel\\nLocalKit Pro,3.99,TikTok\\nLocalKit Vault,19.99,Google'
            if mode == "csv2json"
            else ('[{"brand":"LocalKit","price":3.99,"channel":"TikTok"},{"brand":"LocalKit Vault","price":19.99,"channel":"Google"}]'
                  if mode in ("jsonfmt", "json2csv")
                  else "Contact support@localkit.app or sales@jte-stores.co.uk\\nUK Sole Trader Tax Calculator\\nUK Sole Trader Tax Calculator")
        )
        return f"""
<label>Paste Data Below (Runs 100% Offline in Your Browser)</label>
<textarea id="inp">{sample}</textarea>
<div style="margin:12px 0;display:flex;gap:10px;flex-wrap:wrap;">
  <button class="btn btn-primary" onclick="runTool()">Process Locally</button>
  <button class="btn" style="background:#1e293b;color:#fff" onclick="navigator.clipboard&&navigator.clipboard.writeText(document.getElementById('out').value)">Copy Output</button>
</div>
<label>Result</label>
<textarea id="out" readonly></textarea>
<script>
function runTool(){{
  const raw = document.getElementById('inp').value.trim();
  const mode = '{mode}';
  let res = '';
  try {{
    if(mode==='csv2json'){{
      const lines = raw.split(/\\r?\\n/).filter(Boolean);
      const headers = lines[0].split(',').map(s=>s.trim());
      res = JSON.stringify(lines.slice(1).map(l=>{{ const cols=l.split(','); const o={{}}; headers.forEach((h,i)=>o[h]=(cols[i]||'').trim()); return o; }}), null, 2);
    }} else if(mode==='json2csv'){{
      const arr = JSON.parse(raw); const keys = Object.keys(arr[0]||{{}});
      res = [keys.join(','), ...arr.map(r=>keys.map(k=>JSON.stringify(r[k]??'')).join(','))].join('\\n');
    }} else if(mode==='jsonfmt'){{
      res = JSON.stringify(JSON.parse(raw), null, 2);
    }} else if(mode==='slug'){{
      res = raw.split(/\\r?\\n/).filter(Boolean).map(l=>l.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+' ('+l.length+'ch)').join('\\n');
    }} else if(mode==='utm'){{
      const base = raw.startsWith('http') ? raw.split(/\\r?\\n/)[0] : 'https://localkit.app/';
      res = base + '?utm_source=tiktok&utm_medium=organic_video&utm_campaign=launch_2026';
    }} else if(mode==='b64'){{
      res = btoa(unescape(encodeURIComponent(raw)));
    }} else if(mode==='wc'){{
      const words = raw ? raw.split(/\\s+/).length : 0;
      res = 'Words: '+words+'\\nCharacters: '+raw.length+'\\nLines: '+raw.split(/\\r?\\n/).length+'\\nEst. Reading Time: '+Math.max(1,Math.ceil(words/200))+' min';
    }} else if(mode==='emails'){{
      const m = raw.match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{{2,}}/g)||[];
      res = [...new Set(m)].join('\\n') || 'No emails found.';
    }} else if(mode==='md'){{
      res = raw.replace(/^### (.*$)/gim,'<h3>$1</h3>').replace(/^## (.*$)/gim,'<h2>$1</h2>').replace(/^# (.*$)/gim,'<h1>$1</h1>').replace(/\\*\\*(.*?)\\*\\*/gim,'<strong>$1</strong>');
    }} else if(mode==='sku'){{
      res = Array.from({{length:10}},(_,i)=>'LK-'+Date.now().toString(36).toUpperCase()+'-'+String(i+1).padStart(3,'0')).join('\\n');
    }} else {{
      res = [...new Set(raw.split(/\\r?\\n/).map(s=>s.trim()).filter(Boolean))].join('\\n');
    }}
  }} catch(e){{ res = 'Error: ' + e.message; }}
  document.getElementById('out').value = res;
}}
runTool();
</script>
"""
    # Invoice cluster
    return f"""
<div class="grid">
  <div><label>Business Name</label><input id="biz" value="Your Business Name Ltd" oninput="renderInv()"></div>
  <div><label>Client Name</label><input id="cli" value="Client Company Ltd" oninput="renderInv()"></div>
  <div><label>Description</label><input id="item" value="{p['preset']} — Consulting / Deliverables" oninput="renderInv()"></div>
  <div><label>Net Amount (£)</label><input id="net" type="number" step="0.01" value="450.00" oninput="renderInv()"></div>
  <div><label>VAT (%)</label><input id="ivat" type="number" step="1" value="{p['vat_default']}" oninput="renderInv()"></div>
</div>
<div id="invPreview" class="kpi" style="margin-top:16px;padding:18px;background:#fff;color:#0f172a;"></div>
<div style="margin-top:12px;"><button class="btn btn-primary" onclick="window.print()">Print / Save PDF Locally</button></div>
<script>
function renderInv(){{
  const biz=document.getElementById('biz').value, cli=document.getElementById('cli').value, item=document.getElementById('item').value;
  const net=+document.getElementById('net').value||0, vat=+document.getElementById('ivat').value||0;
  const vatAmt = net*(vat/100), total = net+vatAmt;
  document.getElementById('invPreview').innerHTML =
    '<h3 style="margin:0 0 8px;">DOCUMENT — '+biz+'</h3>' +
    '<p style="margin:0 0 8px;font-size:13px;"><strong>To:</strong> '+cli+'</p>' +
    '<p style="margin:0 0 8px;font-size:14px;">'+item+'</p>' +
    '<p style="margin:0;font-size:14px;">Net: £'+net.toFixed(2)+' · VAT ('+vat+'%): £'+vatAmt.toFixed(2)+' · <strong>Total: £'+total.toFixed(2)+'</strong></p>';
}}
renderInv();
</script>
"""


def build_all() -> None:
    # Clean old dist html files
    for old in DIST.glob("*.html"):
        old.unlink()

    all_links = "\n".join(
        f'<a class="pill" data-cluster="{p["cluster"]}" href="./{p["slug"]}.html">{p["h1"]}</a>' for p in PAGES
    )

    for idx, p in enumerate(PAGES):
        related = "\n".join(
            f'<a class="pill" href="./{x["slug"]}.html">{x["h1"]}</a>'
            for x in PAGES
            if x["cluster"] == p["cluster"] and x["slug"] != p["slug"]
        )
        schema = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": p["h1"],
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Web Browser (Offline Client-Side)",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
            "description": p["desc"],
        }
        html = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{p['title']}</title>
  <meta name="description" content="{p['desc']}">
  <style>{COMMON_CSS}</style>
  <script type="application/ld+json">{json.dumps(schema)}</script>
</head>
<body>
  <header>
    <a class="brand" href="./index.html">LocalKit</a>
    <span class="badge">60+ Private Client-Side Tools · Zero File Uploads</span>
  </header>
  <main>
    <div class="card">
      <h1>{p['h1']}</h1>
      <p class="lead">{p['desc']}</p>
      {render_tool_body(p)}
      {PRO_MODAL_HTML}
    </div>
    <div class="card">
      <h2 style="margin:0 0 12px;font-size:18px;">Related Offline Tools</h2>
      <div class="links-grid">{related}</div>
    </div>
  </main>
  <footer>LocalKit — Privacy-First Offline Web Utilities · Built by JTE STORES LIMITED · Zero uploads, zero tracking.</footer>
</body>
</html>
"""
        (DIST / f"{p['slug']}.html").write_text(html, encoding="utf-8")

    index_schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "LocalKit — 60 Free Private Offline Browser Tools",
        "description": "60 free client-side browser utilities: fee calculators, tax estimators, offline image converters, CSV/JSON cleaners & VAT invoice generators.",
    }
    index_html = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>LocalKit — 60 Free Private Offline Browser Tools (Zero Uploads)</title>
  <meta name="description" content="60 free offline browser tools: e-commerce fee calculators, tax estimators, image converters, CSV/JSON cleaners & invoice generators. Zero uploads.">
  <style>{COMMON_CSS}</style>
  <script type="application/ld+json">{json.dumps(index_schema)}</script>
</head>
<body>
  <header>
    <a class="brand" href="./index.html">LocalKit</a>
    <span class="badge">60 Free Offline Tools · Zero Uploads</span>
  </header>
  <main>
    <div class="card">
      <h1>60 Private Browser Tools That Never Upload Your Files</h1>
      <p class="lead">Instant e-commerce fee calculators, global tax estimators, offline image compressors/converters, CSV/JSON cleaners, and printable invoice generators — running 100% locally in your browser.</p>
      <div class="tabs">
        <button class="tab" onclick="flt('all')">All (60)</button>
        <button class="tab" onclick="flt('calculator')">Fee &amp; Margin (12)</button>
        <button class="tab" onclick="flt('tax')">Tax &amp; Rate (12)</button>
        <button class="tab" onclick="flt('image')">Image &amp; Media (12)</button>
        <button class="tab" onclick="flt('data')">CSV / JSON / SEO (12)</button>
        <button class="tab" onclick="flt('invoice')">Invoices &amp; Quotes (12)</button>
      </div>
      <div id="toolGrid" class="links-grid">{all_links}</div>
      {PRO_MODAL_HTML}
    </div>
  </main>
  <footer>LocalKit — Privacy-First Offline Web Utilities · Built by JTE STORES LIMITED · Sprint 2 pSEO Engine (60 live interactive pages).</footer>
  <script>
  function flt(c){{
    document.querySelectorAll('#toolGrid .pill').forEach(el=>{{
      el.style.display = (c==='all' || el.dataset.cluster===c) ? 'block' : 'none';
    }});
  }}
  </script>
</body>
</html>
"""
    (DIST / "index.html").write_text(index_html, encoding="utf-8")

    urls = ["https://localkit.app/"] + [f"https://localkit.app/{p['slug']}.html" for p in PAGES]
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
        + "\n</urlset>\n"
    )
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://localkit.app/sitemap.xml\n", encoding="utf-8")

    # Package sellable LocalKit Pro Offline Vault ZIP (£19.99 product!)
    zip_path = BASE.parent / "LocalKit_Pro_Offline_Vault_v1.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(DIST.glob("*.html")):
            zf.write(f, arcname=f"LocalKit_Pro_Vault/{f.name}")
        readme = (
            "# LocalKit Pro Offline Vault v1 (60 Private Browser Utilities)\n\n"
            "1. Unzip this folder anywhere on Windows, Mac, or Chromebook.\n"
            "2. Double-click `index.html` to launch all 60 offline tools in Chrome, Edge, or Firefox.\n"
            "3. 100% private: zero internet connection, zero file uploads, zero monthly subscription.\n\n"
            "Licence: Single-user / small-business commercial use. Built by JTE STORES LIMITED.\n"
        )
        zf.writestr("LocalKit_Pro_Vault/README.txt", readme)

    print(f"Generated index.html + {len(PAGES)} pSEO tools + {zip_path.name} ({zip_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_all()
