import requests

URL = "https://uselessfacts.jsph.pl/random.json?language=en"

def get_random_facts():
    try:
        resp = requests.get(URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        print(f"Did you know? {data.get('text', '').strip()}")
    
    except requests.RequestException as e:
        print(f"Error fetching fact: {e}")

def main():
    while True:
        cmd = input("Press Enter to get a random fact or type 'q' to quit: ").strip().lower()
        if cmd == 'q':
            print("Goodbye!")
            break
        get_random_facts()

if __name__ == "__main__":
    main()