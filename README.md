

# 🎮 Game Deal Watchdog

**Developer:** Jyoti Adhikari 

### 🎯 Business Goal

The Game Deal Watchdog monitors live game deals across major stores and alerts the user via email when a matching deal is found. Gamers and consumers often miss deep discounts on digital storefronts because manually checking multiple platforms daily is incredibly tedious. I developed this tool to completely automate this process. This bot connects to the CheapShark API, scans major storefronts (Steam, Epic, GOG, Amazon, etc.) for a specific game, filters by user-defined rating thresholds, and instantly dispatches a formatted email alert containing the best active deals.

---

### 🛠️ Tech Stack & Reliability

 **Python:** Core scripting and data filtering logic.

* **Requests:** For robust HTTP routing and data fetching from the external CheapShark REST API.



* **smtplib:** Handled via a custom `NotificationManager` class for secure, encrypted (TLS) email delivery.



* **python-dotenv:** Ensures enterprise-grade security by isolating all personal emails and app passwords in a local .env file, keeping them completely off version control.



---

### 🚀 How to Run

**1. Install Dependencies:**
Ensure you have Python installed, then run the following command to grab the required libraries:

```bash
pip install requests python-dotenv

```

**2. Configure Credentials:**
Create a .env file in the root directory alongside your scripts and add your email configuration. (Note: You must use an App Password if using Gmail) .

```env
SENDER_EMAIL=your_bot_email@gmail.com
PASSWORD=your_app_password
RECEIVER_EMAIL=your_personal_email@gmail.com

```

**3. Set Target & Execute:**
Open your terminal and run the main script. The watchdog will prompt you for your search parameters.

```bash
python main.py

```

---

### 📊 Expected Output

When executed, the script will ask for the Game Name and the Minimum Deal Rating (0-10) you are willing to accept.

* The bot fetches the live market data and filters it against your criteria.


* If a deal is found, it bypasses your terminal and immediately routes a formatted email straight to your inbox containing:
* The precise game title and storefront name.


* The discounted price vs. the normal price (and total savings percentage).


* A direct, clickable link to instantly grab the deal.




* If no strict match is found, it intelligently falls back to the highest-rated active deal related to your search.
---