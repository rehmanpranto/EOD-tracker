# Cold Call Tracker with Database Backend

This is an EOD (End of Day) tracking system for telesales agents with a Flask backend for persistent data storage.

## Features

✅ **Track daily calls** - Log dials, connections, conversations, pitches, and bookings  
✅ **End-of-day check-in** - Structured questions to reflect on performance  
✅ **Database storage** - All data saved to SQLite database  
✅ **Historical data** - View past reports and performance stats  
✅ **Local storage fallback** - Works offline with automatic sync when backend is available  

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the Flask Backend

```bash
python app.py
```

The backend will start on `http://localhost:5000`

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 3. Open the Application

Open your browser and go to: **`http://localhost:5000`**

## How It Works

### Frontend (HTML)
- **Quick call logging** - Click buttons to log call outcomes
- **Real-time stats** - See totals update instantly
- **EOD checklist** - Answer 7 questions to reflect on your day
- **Generate report** - Creates a formatted report and saves to database

### Backend (Flask)
- **SQLite Database** - Stores all reports persistently
- **REST API** - Endpoints for saving/retrieving reports
- **History tracking** - View past reports and performance metrics
- **Agent stats** - Summary statistics across all sessions

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/reports` | POST | Save today's report |
| `/api/reports/today/<agent_name>` | GET | Get today's report |
| `/api/reports/history/<agent_name>` | GET | Get last 30 reports |
| `/api/reports/<agent_name>/<date>` | GET | Get report for specific date |
| `/api/stats/<agent_name>` | GET | Get summary statistics |

## Database Schema

The SQLite database stores:
- Agent name and session date
- All daily metrics (dials, connections, conversations, pitches, interested, booked)
- Follow-up and interested stage breakdowns
- EOD check-in responses (Q1-Q6)
- Performance rating and improvement notes
- Timestamps

## Usage Tips

1. **First time setup**: Make sure Flask is running before opening the app
2. **Offline mode**: App still works offline using browser storage; data syncs when backend is available
3. **View history**: Click "History" button to see all your past reports and stats
4. **Generate report**: Click "Generate & Copy Report" to create a formatted report and save to database
5. **Reset day**: Click "Reset Day" to clear all entries for today (previous data is still in database)

## Files Structure

```
h:\EOD\
├── index.html           # Frontend (UI)
├── app.py              # Flask backend
├── models.py           # Database models
├── requirements.txt    # Python dependencies
├── eod_tracker.db      # SQLite database (auto-created)
└── README.md           # This file
```

## Troubleshooting

**Backend won't start?**
- Make sure Python 3.7+ is installed
- Run `pip install -r requirements.txt` again
- Check that port 5000 is not in use

**Can't see History button?**
- Refresh the page
- Make sure backend is running

**Data not saving to database?**
- Check browser console for errors (F12)
- Make sure Flask backend is still running
- Check `eod_tracker.db` exists in the h:\EOD\ folder

**Want to stop the backend?**
- Press `Ctrl+C` in the terminal where Flask is running

## Next Steps

- Add export functionality (CSV/Excel)
- Add team dashboard to see all agents' stats
- Add email reports feature
- Add daily targets and goal tracking
