# ==========================================
# BOT NAME: Game Deal Watchdog
# BUSINESS GOAL: Monitors live game deals across major stores and
#                alerts the user via email when a matching deal is found.
# DEVELOPER: Jyoti Adhikari
# REQUIREMENTS: requests, python-dotenv
# ==========================================
# NOTE: Number searches (e.g. "Resident Evil 9") may match years in older titles.
# This is a CheapShark database limitation.

# =====================
# IMPORTS
# =====================
import requests as req
from requests.exceptions import RequestException
from notification_manager import NotificationManager

# =====================
# CONSTANTS
# =====================
STORES = {
    1: 'Steam',
    7: 'GOG',
    25: 'Epic Games Store',
    4: 'Amazon',
    3: 'GreenManGaming',
    11: 'Humble Store'
}
API_ENDPOINT = "https://www.cheapshark.com/api/1.0/deals"
MAX_DEALS_TO_SEND = 3


# =====================
# STEP 1: FETCH DEALS
# Calls CheapShark API with the game name and targeted store IDs.
# Returns deal data on success, or None if the request fails.
# =====================
def fetch_deals(name_of_game):
    id_list = [str(store_id) for (store_id, store_name) in STORES.items()]
    store_ids = ",".join(id_list)

    params = {
        "title": name_of_game,
        "storeID": store_ids
    }

    try:
        response = req.get(API_ENDPOINT, params=params)
        # Safeguard: Raises an error for bad HTTP responses (e.g. 404, 500)
        response.raise_for_status()
        return response.json()

    except RequestException as error:
        # Covers network failures, timeouts, and bad HTTP responses
        print(f"❌ Could not reach the deals API. Check your connection.\n   Reason: {error}")
        return None


# =====================
# STEP 2: FILTER DEALS
# Matches deals by game keyword and minimum rating.
# Falls back to the top-rated deal if no strict match is found.
# Returns a list of matching deals sorted best-first by the API.
# =====================
def filter_deals(all_data, name_of_game, minimum_rating):
    search_keywords = name_of_game.split()
    filtered_data = []

    for deal in all_data:
        game_title = deal["title"].lower()
        deal_rating = float(deal["dealRating"])

        if all(keyword in game_title for keyword in search_keywords) and (deal_rating >= minimum_rating):
            filtered_data.append(deal)

    # Fallback: No strict match found, return best available deal
    if not filtered_data:
        print("⚠️  No exact match found. Showing the best available deal instead.")
        filtered_data.append(all_data[0])

    return filtered_data


# =====================
# STEP 3: USER INPUT
# =====================
print("Welcome to Game Deal Watchdog 🎮")
game_name = input("What game do you want to search for?: ").lower()
min_rating = float(input("Minimum deal rating you'll accept (0-10)?: "))

notifier = NotificationManager()

# =====================
# STEP 4: RUN THE WATCHDOG
# Fetches, filters, and sends email alerts for the top deals found.
# Caps at MAX_DEALS_TO_SEND to avoid inbox flooding.
# =====================
data = fetch_deals(game_name)

if data:
    data_list = filter_deals(data, game_name, min_rating)
    final_list = data_list[:MAX_DEALS_TO_SEND]

    for deal in final_list:
        store_link = f"https://www.cheapshark.com/redirect?dealID={deal['dealID']}"

        msg = (f"🎮 Game: {deal['title'].title()}\n"
               f"🏪 Store: {STORES.get(int(deal['storeID']))}\n"
               f"💰 Sale Price: ${deal['salePrice']} (Normal: ${deal['normalPrice']})\n"
               f"💸 You Save: {float(deal['savings']):.1f}%\n"
               f"📊 Deal Rating: {deal['dealRating']}/10\n"
               f"🔗 Grab the deal: {store_link}")

        email_sent = notifier.send_email(message=msg)
        if email_sent:
            print(f"✅ Deal alert sent for: {deal['title'].title()}")
        else:
            print(f"⚠️  Found a deal but failed to send email for: {deal['title'].title()}")
else:
    print("❌ No deals found. Try a different game name or check your connection.")


