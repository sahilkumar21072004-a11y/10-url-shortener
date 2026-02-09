import pyshorteners

print("🔗 URL SHORTENER TOOL 🔗\n")

url = input("Enter the long URL: ").strip()

try:
    shortener = pyshorteners.Shortener()
    short_url = shortener.tinyurl.short(url)

    print("\n✅ Shortened URL:")
    print(short_url)

except Exception as e:
    print("❌ Error shortening URL.")
    print(e)