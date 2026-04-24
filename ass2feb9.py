# List of AI applications with ML explanations
ai_apps = [
    ("Google Maps / Navigation", "ML predicts traffic by analyzing GPS data, past patterns, and real-time reports."),
    ("YouTube / Netflix Recommendations", "ML studies watch history and similar users to recommend videos or shows."),
    ("Voice Assistants (Alexa, Siri, Google Assistant)", "ML processes speech using NLP models to understand commands."),
    ("Email Spam Filters", "ML classifies emails by learning text patterns and sender behavior."),
    ("Social Media Feeds (Instagram, Facebook, Twitter/X)", "ML ranks posts by predicting engagement based on user activity."),
    ("E-commerce (Amazon, Flipkart)", "ML recommends products by analyzing browsing and purchase history."),
    ("Digital Payments / Banking Apps", "ML detects fraud by spotting unusual transaction patterns."),
    ("Photo Apps (Google Photos, Face Unlock)", "ML uses image recognition to group photos and enable biometric login."),
    ("Music Apps2 (Spotify, Apple Music)", "ML recommends playlists by analyzing listening habits and genres."),
    ("Keyboard Autocorrect & Predictive Text", "ML predicts the next word using typing history and language models.")
]

# Print assignment in a clean format
print("Assignment Name: AI Around Me")
print("Date: 09/02/2026\n")
print("{:<40} | {:<80}".format("AI Application", "ML Explanation"))
print("-"*125)

for app, explanation in ai_apps:
    print("{:<40} | {:<80}".format(app, explanation))
