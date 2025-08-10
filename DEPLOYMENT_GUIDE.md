# 🚀 **Free Deployment Guide for Lunch Tracking System**

## 🆓 **Free Hosting Options**

### **1. 🚀 Render (Recommended - Easiest)**

**Free Tier**: 750 hours/month, automatic deployments, custom domains

#### **Setup Steps:**

1. **Create Render Account**

   - Go to [render.com](https://render.com)
   - Sign up with GitHub (free)

2. **Connect Your Repository**

   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Or create a new repository and push your code

3. **Configure Service**

   - **Name**: `lunch-tracking-system`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main_production:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free

4. **Deploy**
   - Click "Create Web Service"
   - Wait for build to complete
   - Your app will be available at: `https://your-app-name.onrender.com`

---

### **2. 🌐 Railway (Alternative)**

**Free Tier**: 500 hours/month, easy deployment

#### **Setup Steps:**

1. **Create Railway Account**

   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Deploy**
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway will auto-detect Python and deploy

---

### **3. ☁️ Heroku (Legacy - Still Works)**

**Free Tier**: Discontinued, but student accounts available

#### **Setup Steps:**

1. **Create Heroku Account**

   - Go to [heroku.com](https://heroku.com)
   - Sign up (free tier available for students)

2. **Install Heroku CLI**

   ```bash
   # macOS
   brew install heroku/brew/heroku

   # Windows
   # Download from heroku.com
   ```

3. **Deploy**
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   ```

---

## 📁 **Required Files for Deployment**

Make sure you have these files in your repository:

- ✅ `main_production.py` - Production-ready main app
- ✅ `requirements.txt` - Python dependencies
- ✅ `render.yaml` - Render configuration (optional)
- ✅ `database.py` - Database configuration
- ✅ `models.py` - Database models
- ✅ `schemas.py` - Data schemas
- ✅ `auth.py` - Authentication utilities
- ✅ `templates/` - HTML templates
- ✅ `static/` - CSS, JS, and images

---

## 🔧 **Pre-Deployment Checklist**

### **1. Update Database for Production**

```python
# In database.py, change to:
SQLALCHEMY_DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "sqlite:///./lunch_tracking.db"
)
```

### **2. Environment Variables**

Set these in your hosting platform:

- `PORT` - Usually auto-set by platform
- `DATABASE_URL` - For external databases (optional)

### **3. Static Files**

Ensure your `static/` folder contains:

- `css/style.css`
- `barcodes/` (will be created automatically)

---

## 🚀 **Quick Deploy Commands**

### **For Render:**

1. Push code to GitHub
2. Connect repository in Render
3. Deploy automatically

### **For Railway:**

1. Push code to GitHub
2. Connect in Railway
3. Auto-deploy

### **For Heroku:**

```bash
git add .
git commit -m "Ready for deployment"
git push heroku main
```

---

## 🌍 **Post-Deployment**

### **1. Test Your App**

- Visit your deployed URL
- Test QR code scanning
- Create test users
- Verify lunch tracking

### **2. Custom Domain (Optional)**

- Render: Settings → Custom Domains
- Railway: Settings → Domains
- Heroku: Settings → Domains

### **3. Monitor Usage**

- Check free tier limits
- Monitor performance
- Set up alerts if needed

---

## 💡 **Pro Tips**

### **1. Database Persistence**

- Free tiers often reset data
- Consider external database for production
- SQLite works but data may be lost

### **2. Performance**

- Free tiers have limited resources
- Optimize for low memory usage
- Use efficient database queries

### **3. Security**

- Change default secret keys
- Use environment variables
- Enable HTTPS (automatic on most platforms)

---

## 🎯 **Recommended Approach**

1. **Start with Render** (easiest, most generous free tier)
2. **Use `main_production.py`** (production-ready)
3. **Test thoroughly** before going live
4. **Monitor usage** to stay within free limits

---

## 🆘 **Troubleshooting**

### **Common Issues:**

1. **Build Fails**

   - Check `requirements.txt` versions
   - Verify Python version compatibility

2. **App Won't Start**

   - Check start command
   - Verify port configuration

3. **Database Errors**

   - Ensure tables are created
   - Check database permissions

4. **Static Files Missing**
   - Verify `static/` folder structure
   - Check file permissions

---

**🎉 Your lunch tracking system will be live on the internet for free!**

_Choose Render for the easiest deployment experience._
