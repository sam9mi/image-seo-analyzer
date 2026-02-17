# 🖼️ Image SEO Analyzer Tool

A professional web-based tool for analyzing website images and generating SEO-optimized recommendations.

## Features

✅ **Analyze Any Website** - Enter any URL and get instant image SEO analysis
✅ **Visual Previews** - See image thumbnails alongside recommendations
✅ **Priority-Based** - Issues categorized as Critical, High, Medium, or Low priority
✅ **SEO Recommendations** - Get optimized ALT text and filename suggestions
✅ **Excel Export** - Download professional reports ready for client delivery
✅ **Reusable** - Analyze unlimited websites without rebuilding reports

## Quick Start

### Option 1: One-Command Start (Recommended)
```bash
./start.sh
```

Then open your browser to: **http://localhost:5000**

### Option 2: Manual Start
```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
python app.py
```

## How to Use

1. **Start the Tool**
   - Run `./start.sh` in the terminal
   - Wait for "Running on http://0.0.0.0:5000" message

2. **Open in Browser**
   - Navigate to http://localhost:5000
   - You'll see the Image SEO Analyzer interface

3. **Analyze a Website**
   - Enter any website URL (e.g., `example.com` or `https://example.com`)
   - Click "🔍 Analyze Images"
   - Wait for analysis to complete

4. **Review Results**
   - See summary statistics (Critical, High, Medium, Low priority issues)
   - Scroll through each image with:
     - Visual thumbnail
     - Current ALT text and filename
     - SEO-optimized recommendations
     - Issue description

5. **Download Report**
   - Click "📊 Download Excel Report"
   - Get a professionally formatted Excel file
   - Ready to share with clients or implement

## What It Analyzes

### ALT Text Issues
- ❌ Missing ALT text (Critical)
- ⚠️ Too short/generic ALT text
- ✅ Generates descriptive, keyword-rich alternatives

### Filename Issues
- ❌ Generic camera filenames (IMG_1234.jpg, DSC0001.jpg)
- ⚠️ Filenames with dimensions (image-300x300.jpg)
- ⚠️ Non-descriptive filenames
- ✅ Suggests SEO-friendly, hyphenated alternatives

## Excel Report Format

The exported Excel file follows your standard on-page optimization format:

| Image # | Current ALT | Recommended ALT | Current Filename | Recommended Filename |
|---------|-------------|-----------------|------------------|---------------------|
| 1       | Empty       | Descriptive text | img123.jpg      | descriptive-name.jpg |

- Empty ALT cells highlighted in red
- Clean, professional formatting
- Ready for client delivery

## Requirements

- Python 3.7+
- Internet connection (for analyzing websites)

## Troubleshooting

**Port 5000 already in use?**
```bash
# Edit app.py and change the port number:
app.run(debug=True, host='0.0.0.0', port=5001)
```

**Can't analyze a website?**
- Make sure the URL is publicly accessible
- Check if the website blocks automated requests
- Try adding `https://` to the URL

**Images not loading?**
- Some websites may block image hotlinking
- The tool still captures and recommends improvements
- Placeholders will show if images can't load

## Project Structure

```
image-seo-analyzer/
├── app.py              # Flask backend server
├── templates/
│   └── index.html      # Web interface
├── requirements.txt    # Python dependencies
├── start.sh           # Quick start script
└── README.md          # This file
```

## Use Cases

1. **Client Audits** - Analyze client websites and deliver professional reports
2. **SEO Optimization** - Identify and fix image SEO issues quickly
3. **Competitor Analysis** - Review competitor image optimization
4. **Quality Assurance** - Check websites before launch
5. **Training** - Teach teams about image SEO best practices

## Tips for Best Results

- Use the recommended ALT text as a starting point, customize for context
- Implement filename changes before uploading new images
- Prioritize Critical and High priority issues first
- Re-analyze after implementing changes to verify improvements

## Support

For issues or questions, check the error messages in the web interface. Most issues are related to:
- Invalid URLs
- Websites blocking automated access
- Network connectivity

---

**Made for professional SEO analysts and digital marketers** 🚀
