# Quick Start Guide - AI Interview System

## Prerequisites
- Python 3.9+ installed
- Node.js 14+ installed
- MongoDB Atlas connection (check `.env` file)
- Groq API key (check `.env` file)

## Step 1: Install Dependencies

### Backend
```bash
cd agentic-interview-ai-major-project-main
pip install -r requirements.txt
```

**Verify**: You should see `python-multipart` in the list:
```bash
pip list | grep multipart
# Output: python-multipart 0.0.6+
```

### Frontend
```bash
cd frontend
npm install
```

## Step 2: Verify Environment

Check `.env` file has these variables:
```
GROQ_API_KEY=gsk_KSkupNPuZ5...
MONGO_URI=mongodb+srv://...
```

If `.env` is missing, create it in the project root with the above values.

## Step 3: Start Backend

From project root directory:
```bash
python backend/app.py
```

**Expected Output**:
```
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Verify Backend Health**:
Open browser and go to: http://localhost:8000/health

Should return: `{"status":"ok"}`

## Step 4: Start Frontend (New Terminal)

```bash
cd frontend
npm start
```

**Expected**:
- Browser opens automatically to http://localhost:3000
- React app loads with "Adaptive AI Interview" title

## Step 5: Test Interview

### Input Form:
- **Name**: John Doe (or any name)
- **User ID**: user123 (or any unique ID)
- **Mode**: Text
- **Resume**: Select a PDF or TXT file

### Click "Start Interview"

### Monitor Logs:

**Backend Console** (python terminal):
```
[DEBUG] /start_interview endpoint hit
[DEBUG] Starting interview for user: user123, name: John Doe, mode: text
[DEBUG] Resume received: resume.pdf
[DEBUG] Resume file read successfully: 45000 bytes
[DEBUG] PDF parsed successfully
[DEBUG] Extracted text length: 5000
[DEBUG] Final extracted skills: ['Python', 'SQL']
[DEBUG] Created session_id: 507f1f77bcf86cd799439011
[DEBUG] Resume attached to session
[DEBUG] Active sessions: ['507f1f77bcf86cd799439011']
[DEBUG] /start_interview returning response: {...}
```

**Frontend Console** (Browser F12 → Console):
```
[API] Starting interview with: {name: "John Doe", user_id: "user123", mode: "text", resume_name: "resume.pdf"}
[API] POST /start_interview
[API] Response 200 from /start_interview
```

## Expected Result

✅ Interview screen appears  
✅ First question is displayed  
✅ No "Failed to start interview" error  
✅ No network/CORS errors  
✅ Session ID is created  

---

## Troubleshooting

### Issue: "Failed to start interview" / Network Error

**Solution 1**: Check backend is running
```bash
# Open new terminal
curl http://localhost:8000/health
# Should return: {"status":"ok"}
```

**Solution 2**: Check port 8000 is correct
```bash
# In browser address bar, go to:
http://localhost:8000/health
# Should show: {"status":"ok"}
```

**Solution 3**: Check frontend is using port 8000
- Open `frontend/src/api.js`
- Verify: `baseURL: "http://localhost:8000"`

**Solution 4**: Install python-multipart
```bash
pip install python-multipart
```

### Issue: "Module not found" error

```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: MongoDB connection error

- Check `.env` has valid `MONGO_URI`
- Verify MongoDB Atlas cluster is accessible
- Check IP whitelist in MongoDB Atlas

### Issue: Groq API error

- Check `.env` has valid `GROQ_API_KEY`
- Verify API key is active in Groq dashboard

---

## Port Reference

| Service | Port | URL |
|---------|------|-----|
| Backend API | 8000 | http://localhost:8000 |
| Frontend React | 3000 | http://localhost:3000 |
| MongoDB | N/A | Connected via MONGO_URI |

---

## API Endpoints (for reference)

| Method | Route | Purpose |
|--------|-------|---------|
| GET | `/health` | Health check |
| POST | `/start_interview` | Start new interview session |
| POST | `/answer` | Submit answer to question |
| POST | `/next_question` | Get next question |
| GET | `/dashboard/{user_id}` | Get user interview history |

---

## Common Issues & Solutions

| Problem | Solution |
|---------|----------|
| Port 8000 already in use | Kill process on port 8000 or use different port in app.py |
| python-multipart not installed | `pip install python-multipart` |
| CORS error | Restart backend (should be fixed automatically) |
| Resume not parsing | Use PDF or TXT file, check file size |
| No skills extracted | Default to Python, check resume content |
| Session not created | Check MongoDB connection and logs |

---

## Development Tips

### Enable More Debugging
Edit `backend/app.py` and change logging level:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test API Manually
```bash
# Test health check
curl http://localhost:8000/health

# Test with sample data (requires multipart form)
curl -X POST http://localhost:8000/start_interview \
  -F "name=John" \
  -F "user_id=user1" \
  -F "mode=text" \
  -F "resume=@resume.pdf"
```

### Check Active Sessions
Add print in backend to list sessions:
```python
print(f"Active sessions: {list(service.sessions.keys())}")
```

---

**System is ready to test! Follow steps 1-5 above.**
