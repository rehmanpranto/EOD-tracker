# Telesales EOD Tracker & Automator

A lightweight web app to streamline cold call tracking and automate End of Day (EOD) reports. Built with HTML, Vanilla JS & Tailwind CSS. Features 'farthest-stage' logic to minimize clicks, auto-save via localStorage to prevent data loss, and a one-click clipboard export to instantly format daily metrics for team channel updates.

## 🚀 Features

* **"Farthest-Stage" Logic:** Reduces manual clicks. Marking a lead as "Booked" automatically increments the preceding dial, connection, conversation, and pitch counts.
* **Zero-Data Loss (Auto-Save):** Uses the browser's `localStorage` to save your numbers and notes instantly. Your data is safe from accidental tab closures or page refreshes.
* **Live Metrics Dashboard:** Real-time visual feedback on Total Dials, Total Conversations, and Total Books to help pace daily targets.
* **One-Click Export:** Parses quantitative data and qualitative check-in answers into a perfectly formatted, plain-text EOD report copied straight to your clipboard.
* **Distraction-Free UI:** Clean, minimalist design meant to sit quietly on a second monitor during active dialing hours.

## 🛠️ Tech Stack

* **Frontend:** HTML5, Vanilla JavaScript (ES6+)
* **Styling:** Tailwind CSS (via CDN)
* **Storage:** Web Storage API (`localStorage`)

## 💻 Getting Started

Since this is a client-side, single-file application, no complex installation, dependencies, or build processes are required.

1. Clone this repository:
   ```bash
   git clone [https://github.com/yourusername/telesales-eod-tracker.git](https://github.com/yourusername/telesales-eod-tracker.git)
