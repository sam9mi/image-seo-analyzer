# 🔧 How to Update Your Render Deployment

Your app is deployed but not finding images. I've fixed the issue! Here's how to update it:

## Quick Update (5 minutes)

### Option 1: Update via GitHub (Recommended)

1. **Go to your GitHub repository**
   - Find your `image-seo-analyzer` repo

2. **Update app.py file**
   - Click on `app.py`
   - Click the pencil icon (Edit)
   - Replace ALL content with the new version from this folder
   - Or download the updated `app.py` and upload it

3. **Commit changes**
   - Scroll down
   - Add commit message: "Fix image scraping and error handling"
   - Click "Commit changes"

4. **Auto-deploy**
   - Render will automatically detect the change
   - Wait 2-3 minutes for redeployment
   - Your app will be updated!

---

### Option 2: Manual File Upload to GitHub

1. **Download the updated files:**
   - Get the new `app.py` from this folder

2. **Go to GitHub repository:**
   - Navigate to your repo
   - Click "Add file" → "Upload files"
   - Drag the new `app.py`
   - Check "Replace existing file"
   - Commit changes

3. **Render auto-redeploys:**
   - Wait for automatic redeployment
   - Done!

---

## What Was Fixed?

✅ **Better error handling** - Now shows clear error messages
✅ **Lazy-loaded image support** - Finds images loaded via JavaScript
✅ **Increased timeout** - Changed from 10s to 30s
✅ **Better headers** - More realistic browser headers
✅ **Debug logging** - See what's happening in Render logs
✅ **PORT configuration** - Proper Render.com compatibility

---

## Check If It Worked

1. **Go to your Render app:**
   ```
   https://image-seo-analyzer.onrender.com
   ```

2. **Test with any URL:**
   - Try: `merckandassociates.com`
   - Or: `outsidelandscapegroup.com`

3. **You should now see:**
   - Images listed with thumbnails
   - Priority badges (Critical/High/Medium/Low)
   - Recommendations
   - Excel download working

---

## View Logs (Optional)

If still not working, check Render logs:

1. Go to Render Dashboard
2. Click your service
3. Click "Logs" tab
4. Look for lines starting with `[INFO]` or `[ERROR]`
5. See what's happening when you analyze a URL

---

## Alternative: Redeploy from Scratch

If update doesn't work:

1. **In Render Dashboard:**
   - Go to your service
   - Click "Manual Deploy" → "Clear build cache & deploy"

2. **Or start fresh:**
   - Delete service in Render
   - Create new one with updated code
   - Follow original deployment guide

---

## Need Help?

**Common Issues:**

**"Still showing 0 images"**
- Check Render logs for errors
- Try different websites
- Make sure GitHub was updated

**"App not redeploying"**
- Go to Render → Manual Deploy
- Click "Deploy latest commit"

**"Getting errors"**
- Check Render logs
- The new code has better error messages
- You'll see exactly what went wrong

---

## Files to Update

Only need to update:
- ✅ `app.py` (main fixes here)

Optional but recommended:
- `requirements.txt` (already correct)
- `Procfile` (already correct)

---

Your tool will work much better after this update! 🚀
