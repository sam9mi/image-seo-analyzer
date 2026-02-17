from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import io
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import re

app = Flask(__name__)
CORS(app)

def clean_filename(filename):
    """Extract just the filename from URL"""
    return filename.split('/')[-1].split('?')[0]

def is_generic_filename(filename):
    """Check if filename is generic/non-descriptive"""
    generic_patterns = [
        r'^IMG_\d+',
        r'^DSC\d+',
        r'^CAM\d+',
        r'^image[_-]?\d+',
        r'^photo[_-]?\d+',
        r'^pic[_-]?\d+',
        r'^\d+\.jpg',
        r'^\d+\.png',
    ]
    return any(re.match(pattern, filename, re.IGNORECASE) for pattern in generic_patterns)

def has_dimensions_in_name(filename):
    """Check if filename contains dimension patterns like 300x300"""
    return bool(re.search(r'\d{2,4}x\d{2,4}', filename))

def generate_seo_recommendation(img_data, idx, domain):
    """Generate SEO-optimized recommendations for an image"""
    alt = img_data.get('alt', '')
    filename = clean_filename(img_data.get('src', ''))

    # Determine priority and issues
    issues = []
    priority = "Low"

    if not alt or alt.strip() == '':
        issues.append("Missing ALT text - Critical SEO issue")
        priority = "Critical"
    elif len(alt) < 5:
        issues.append("ALT text too short - not descriptive enough")
        priority = "High"

    if is_generic_filename(filename):
        issues.append("Generic filename - needs descriptive keywords")
        if priority not in ["Critical", "High"]:
            priority = "High"
    elif has_dimensions_in_name(filename):
        issues.append("Filename contains dimensions - not SEO friendly")
        if priority not in ["Critical", "High"]:
            priority = "Medium"

    # Generate recommended ALT text
    if not alt or len(alt) < 5:
        rec_alt = f"Descriptive alt text needed for image {idx}"
    else:
        # Keep existing alt but suggest improvements
        rec_alt = alt.strip()
        if len(alt.split()) < 3:
            rec_alt = f"{alt} - add more descriptive details"

    # Generate recommended filename
    if is_generic_filename(filename) or has_dimensions_in_name(filename):
        ext = filename.split('.')[-1] if '.' in filename else 'jpg'
        rec_filename = f"descriptive-image-name-{idx}.{ext}"
    else:
        # Clean up existing filename
        name_parts = filename.rsplit('.', 1)
        name = name_parts[0].lower()
        name = re.sub(r'[_\s]+', '-', name)
        name = re.sub(r'[^a-z0-9-]', '', name)
        name = re.sub(r'-+', '-', name).strip('-')
        ext = name_parts[1] if len(name_parts) > 1 else 'jpg'
        rec_filename = f"{name}.{ext}"

    issue_text = " | ".join(issues) if issues else "Filename could be more descriptive"

    return {
        'recommended_alt': rec_alt,
        'recommended_filename': rec_filename,
        'issue': issue_text,
        'priority': priority
    }

def scrape_images(url):
    """Scrape all images from a given URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        images = []
        domain = urlparse(url).netloc

        for idx, img in enumerate(soup.find_all('img'), 1):
            src = img.get('src', '')
            if not src:
                continue

            # Convert relative URLs to absolute
            full_url = urljoin(url, src)

            # Skip data URLs and very small images
            if src.startswith('data:') or 'spacer' in src.lower():
                continue

            alt_text = img.get('alt', '').strip()

            img_data = {
                'index': idx,
                'src': full_url,
                'alt': alt_text if alt_text else '(no alt text)',
                'filename': clean_filename(src)
            }

            # Generate SEO recommendation
            recommendation = generate_seo_recommendation(img_data, idx, domain)
            img_data.update(recommendation)

            images.append(img_data)

        return {'success': True, 'images': images, 'url': url, 'domain': domain}

    except Exception as e:
        return {'success': False, 'error': str(e)}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    url = data.get('url', '')

    if not url:
        return jsonify({'success': False, 'error': 'URL is required'})

    # Add protocol if missing
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    result = scrape_images(url)
    return jsonify(result)

@app.route('/export', methods=['POST'])
def export_excel():
    data = request.get_json()
    images = data.get('images', [])
    url = data.get('url', '')

    # Create Excel file
    wb = Workbook()
    sheet = wb.active
    sheet.title = "Image Optimization"

    # Header
    sheet['A1'] = "Current URL"
    sheet['B1'] = url
    sheet.merge_cells('B1:E1')

    sheet['A2'] = "Image Optimization"
    sheet.merge_cells('A2:E2')

    # Column headers
    headers = ["Image #", "Current ALT", "Recommended ALT & Title Text", "Current Image File Name", "Recommended Image File Name"]
    for col, header in enumerate(headers, start=1):
        cell = sheet.cell(row=3, column=col)
        cell.value = header
        cell.font = Font(bold=True, size=11)
        cell.fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)

    # Data rows
    for idx, img in enumerate(images, start=4):
        sheet.cell(row=idx, column=1).value = img.get('index', idx-3)
        sheet.cell(row=idx, column=2).value = "Empty" if img.get('alt') == '(no alt text)' else img.get('alt')
        sheet.cell(row=idx, column=3).value = img.get('recommended_alt')
        sheet.cell(row=idx, column=4).value = img.get('filename')
        sheet.cell(row=idx, column=5).value = img.get('recommended_filename')

        # Highlight empty ALT text
        if img.get('alt') == '(no alt text)':
            sheet.cell(row=idx, column=2).fill = PatternFill(start_color='FF6B6B', end_color='FF6B6B', fill_type='solid')

    # Column widths
    sheet.column_dimensions['A'].width = 10
    sheet.column_dimensions['B'].width = 35
    sheet.column_dimensions['C'].width = 50
    sheet.column_dimensions['D'].width = 45
    sheet.column_dimensions['E'].width = 45

    # Save to BytesIO
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)

    domain = urlparse(url).netloc.replace('www.', '')
    filename = f"{domain}-image-optimization.xlsx"

    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=filename
    )

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
