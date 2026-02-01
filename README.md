# Healthcare Chatbot - Web Version 🏥🌐

AI-powered symptom analysis and disease prediction web application.

## 🎉 NEW: Streamlit Web App

This version has been **converted to a web application** using Streamlit, making it deployable on cloud platforms like Render, Streamlit Cloud, and Heroku.

### What Changed?

- ✅ **TKinter → Streamlit**: Desktop GUI converted to web interface
- ✅ **Cloud-Ready**: Runs on Render, Heroku, Streamlit Cloud
- ✅ **Same ML Models**: All prediction logic intact
- ✅ **Mobile-Friendly**: Responsive web design
- ✅ **Easy Deployment**: One-click deploy options

## 🚀 Quick Deploy to Render

### Option 1: Automated Deployment (Recommended)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Healthcare chatbot web app"
   git push origin main
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render will auto-detect `render.yaml` and deploy!

### Option 2: Manual Configuration

If you don't have `render.yaml` auto-detected:

**Build Command:**
```bash
chmod +x build.sh && ./build.sh
```

**Start Command:**
```bash
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true
```

**Environment:**
- Runtime: Python
- Python Version: 3.11.9

## 🖥️ Local Development

### Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Download spacy model
python -m spacy download en_core_web_sm

# Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Using Docker (Optional)

```bash
# Build
docker build -t healthcare-chatbot .

# Run
docker run -p 8501:8501 healthcare-chatbot
```

## 📋 Features

- 🔍 **Symptom Analysis**: Input symptoms, get disease predictions
- 💬 **Interactive Chat**: Natural conversation interface
- 🧠 **ML-Powered**: Trained on medical symptom data
- 📊 **Disease Info**: Detailed descriptions and precautions
- 📱 **Responsive**: Works on desktop, tablet, and mobile
- ☁️ **Cloud-Ready**: Deploy anywhere

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **ML Models**: Scikit-learn, PyTorch
- **NLP**: Spacy, Huggingface Transformers
- **Backend**: Python 3.11

## 📖 How to Use

1. **Visit the Web App** (once deployed)
2. **Enter Your Name** to start
3. **Describe Symptoms** in the chat
4. **Answer Questions** about your symptoms
5. **Get Predictions** with disease information

### Example Symptoms:

```
fever
headache
stomach_pain
cough
nausea
fatigue
skin_rash
chest_pain
```

*Use underscores for multi-word symptoms*

## 🌐 Deployment Options

### Streamlit Cloud (Easiest - FREE)

1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repo and deploy
4. Done! 🎉

### Render (Recommended - FREE)

1. Push to GitHub
2. Connect to Render
3. Auto-deploys with `render.yaml`
4. Get public URL

### Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py --server.port=\$PORT --server.address=0.0.0.0" > Procfile

# Deploy
heroku create your-app-name
git push heroku main
```

### Railway

```bash
railway login
railway init
railway up
```

## 📁 Project Structure

```
HealthCare_ChatBot/
├── app.py                          # Streamlit web app (MAIN FILE)
├── bot.py                          # ML/NLP logic
├── nn_model.py                     # Neural network
├── chatbot_model                   # Trained model
├── chatbot_modelsave              # Model checkpoint  
├── data.pth                        # PyTorch weights
├── requirements.txt                # Python dependencies
├── runtime.txt                     # Python version
├── render.yaml                     # Render config
├── build.sh                        # Build script
├── Health_Care_App.py             # Original TKinter (desktop only)
└── README.md                       # This file
```

## ⚙️ Configuration

### Environment Variables (Optional)

```bash
# For production
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
STREAMLIT_SERVER_HEADLESS=true
```

### Customization

Edit `app.py` to customize:
- Colors and styling (CSS section)
- Welcome message
- Sidebar content
- Layout

## 🔧 Troubleshooting

### Build Fails on Render

**Issue**: Dependencies not installing  
**Solution**: Check `runtime.txt` specifies Python 3.11.9

### App Won't Start

**Issue**: Missing spacy model  
**Solution**: Ensure `build.sh` runs: `python -m spacy download en_core_web_sm`

### Import Errors

**Issue**: Module not found  
**Solution**: Verify all files from original project are included

### Slow First Load

**Issue**: Downloading models takes time  
**Solution**: Normal on first run. Models are cached after.

## 📊 Performance

- **Cold Start**: ~30-60 seconds (first time)
- **Warm Start**: <5 seconds
- **Response Time**: <2 seconds per query

## 🔒 Security & Privacy

- ⚠️ **Educational Use Only**: Not for actual medical diagnosis
- 🔐 No data is stored permanently
- 📝 Chat history is session-based (clears on refresh)
- 🚫 No personal health data collected

## 🆚 Desktop vs Web Version

| Feature | Desktop (TKinter) | Web (Streamlit) |
|---------|-------------------|-----------------|
| Deployment | Local only | Cloud ✅ |
| Access | Single computer | Anywhere 🌐 |
| Updates | Manual reinstall | Auto-deploy ✅ |
| Mobile | ❌ | ✅ |
| Sharing | Send .exe | Share URL ✅ |

## 📈 Scaling

For high traffic:
1. Upgrade Render plan
2. Use caching (`@st.cache_data`)
3. Optimize model loading
4. Consider serverless deployment

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test locally: `streamlit run app.py`
5. Submit pull request

## 📄 License

Educational use only. Not for commercial medical diagnosis.

## 👥 Credits

**Original Desktop Version:**
- Project Mentor: Mr. Prashant Kumar Yadav
- Developers: Durgesh Maurya, Dimpla, Dev Sharan Yadav

**Web Conversion:**
- Converted from TKinter to Streamlit
- Cloud deployment optimization
- Fixed Python 3.13 compatibility

## 🔗 Links

- [Streamlit Docs](https://docs.streamlit.io)
- [Render Docs](https://render.com/docs)
- [Spacy](https://spacy.io)
- [Hugging Face](https://huggingface.co)

## ⚠️ Disclaimer

**This is an educational project.** Always consult qualified healthcare professionals for medical advice. This chatbot should not be used for actual medical diagnosis or treatment decisions.

## 🎯 Next Steps

1. **Deploy to Render**: Follow Quick Deploy instructions above
2. **Test the Web App**: Try different symptoms
3. **Customize**: Modify styling and content
4. **Share**: Send the URL to others

---

**Version**: 2.0.0 (Web App)  
**Updated**: February 2026  
**Status**: ✅ Production Ready
