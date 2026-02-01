# Render Deployment Guide for Healthcare Chatbot

## ✅ Ready to Deploy to Render

This Healthcare Chatbot has been **fully converted to a Streamlit web app** and is ready for immediate deployment on Render.

## 🎯 Quick Deploy (5 Minutes)

### Step 1: Push to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Healthcare Chatbot - Streamlit Web App"

# Create GitHub repo and push
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Render

1. **Go to [render.com](https://render.com)** and sign in (free account)

2. **Click "New +" → "Web Service"**

3. **Connect Your Repository**:
   - Select "Connect a repository"
   - Choose your GitHub account
   - Select the healthcare chatbot repository

4. **Render Auto-Detects Everything!**
   - Render will find `render.yaml` and auto-configure
   - Name: `healthcare-chatbot` (or your choice)
   - Region: Choose closest to you
   - Plan: **Free**

5. **Click "Create Web Service"**

6. **Wait for Build** (~5-10 minutes first time):
   - Installing dependencies...
   - Downloading Spacy model...
   - Starting app...

7. **Done!** 🎉
   - Your app will be live at: `https://healthcare-chatbot-xxxx.onrender.com`

## 🔧 Manual Configuration (If render.yaml Not Detected)

If Render doesn't auto-detect `render.yaml`, configure manually:

### Build Command:
```bash
chmod +x build.sh && ./build.sh
```

### Start Command:
```bash
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true
```

### Environment Variables:
```
PYTHON_VERSION = 3.11.9
```

### Settings:
- **Environment**: Python
- **Plan**: Free
- **Auto-Deploy**: Yes (recommended)

## 📋 What Happens During Build

1. **Python Installation**: Render installs Python 3.11.9
2. **Dependencies**: Installs from `requirements.txt`
   - streamlit
   - numpy, pandas, scipy
   - scikit-learn
   - torch
   - transformers
   - spacy
3. **Spacy Model**: Downloads `en_core_web_sm`
4. **App Start**: Launches Streamlit server

## ✅ Verification Checklist

After deployment, verify:

- [ ] App loads without errors
- [ ] Name input works
- [ ] Chat interface appears
- [ ] Bot responds to symptoms
- [ ] Questions work (Yes/No buttons)
- [ ] Disease predictions show
- [ ] No console errors

## 🔍 Testing Your Deployed App

1. **Visit Your URL**: `https://your-app.onrender.com`

2. **Test Flow**:
   ```
   Enter name: John
   → Bot: Welcome message appears
   
   Enter symptom: fever
   → Bot: Asks follow-up questions
   
   Answer questions: Yes/No
   → Bot: Shows disease prediction
   ```

3. **Common Test Symptoms**:
   - `fever`
   - `headache`
   - `stomach_pain`
   - `cough`

## 🚨 Troubleshooting

### Issue 1: Build Fails - Numpy Error
**Error**: `ERROR: numpy build failed`

**Solution**: Check `runtime.txt` has:
```
python-3.11.9
```
Not 3.13.x (numpy issues)

### Issue 2: App Won't Start - Module Not Found
**Error**: `ModuleNotFoundError: No module named 'streamlit'`

**Solution**: Verify `requirements.txt` includes:
```
streamlit>=1.28.0
```

### Issue 3: Spacy Model Missing
**Error**: `Can't find model 'en_core_web_sm'`

**Solution**: Ensure `build.sh` runs:
```bash
python -m spacy download en_core_web_sm
```

### Issue 4: Port Binding Error
**Error**: `No open ports detected`

**Solution**: Check start command has:
```bash
--server.port=$PORT --server.address=0.0.0.0
```

### Issue 5: App Crashes on Startup
**Error**: `Exit code 1`

**Solution**: Check logs in Render dashboard:
- Look for Python errors
- Verify all model files are in repo
- Check file paths in `bot.py`

## 📊 Performance on Free Plan

**First Load (Cold Start)**:
- ~50 seconds (Render spins up instance)
- Downloads models if needed

**Subsequent Loads**:
- < 5 seconds (instance stays warm)

**After Inactivity**:
- Instance spins down after 15 mins
- Next request triggers cold start

**Upgrade for Better Performance**:
- Starter plan: Always-on instances
- No cold starts
- Faster response

## 🔄 Updating Your App

### Automatic (Recommended)

1. Make changes locally
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Update disease database"
   git push
   ```
3. Render auto-deploys! ✅

### Manual

In Render dashboard:
1. Go to your service
2. Click "Manual Deploy" → "Deploy latest commit"

## 💰 Cost Breakdown

**Free Plan**:
- ✅ 750 hours/month (enough for 24/7)
- ✅ Auto-sleep after 15 mins inactivity
- ✅ Spins up on request
- ⚠️ 50-second cold starts
- ⚠️ Spins down with inactivity

**Paid Plans** (if you want faster performance):
- Starter ($7/mo): Always on, no cold starts
- Standard ($25/mo): More resources, faster

## 📈 Monitoring

In Render dashboard:
- **Logs**: See app output and errors
- **Metrics**: CPU, memory usage
- **Events**: Build and deploy history

## 🌐 Custom Domain (Optional)

1. In Render dashboard → Settings
2. Add custom domain: `chatbot.yourdomain.com`
3. Update DNS records
4. SSL certificate auto-provisions

## 🔐 Security

**Free Plan**:
- ✅ HTTPS enabled by default
- ✅ Environment variables encrypted
- ✅ Auto security updates

**Best Practices**:
- Don't commit API keys to git
- Use environment variables for secrets
- Enable branch protection on GitHub

## 📞 Support

**Render Issues**:
- Check [Render docs](https://render.com/docs)
- [Render status page](https://status.render.com)
- [Render community](https://community.render.com)

**App Issues**:
- Check logs in Render dashboard
- Test locally: `streamlit run app.py`
- Verify all files committed to GitHub

## ✨ Success Indicators

Your app is working correctly if:

✅ URL loads homepage  
✅ Name input appears  
✅ Chat interface works  
✅ Bot responds to symptoms  
✅ Questions appear  
✅ Predictions show  
✅ No errors in logs  

## 🎯 Next Steps After Deployment

1. **Share the URL** with users
2. **Monitor logs** for errors
3. **Gather feedback** for improvements
4. **Update regularly** via git push
5. **Consider upgrade** if popular

## 🔗 Useful Links

- [Your Render Dashboard](https://dashboard.render.com)
- [Render Python Docs](https://render.com/docs/deploy-python)
- [Streamlit Deployment](https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app)
- [GitHub Actions for CI/CD](https://docs.github.com/en/actions)

---

## Summary

**Build Command**: `chmod +x build.sh && ./build.sh`  
**Start Command**: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true`  
**Python Version**: 3.11.9  
**Plan**: Free  
**Deploy Time**: ~5-10 minutes  

**Your app will be live at**: `https://your-chosen-name.onrender.com`

🎉 **Happy Deploying!**
