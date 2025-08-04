import string, random, json, os

STORAGE_FILE = 'storage.json'

def load_data():
    if os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(STORAGE_FILE, 'w') as f:
        json.dump(data, f)

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def shorten_url(long_url):
    data = load_data()
    for code, url in data.items():
        if url == long_url:
            return code
    short_code = generate_code()
    while short_code in data:
        short_code = generate_code()
    data[short_code] = long_url
    save_data(data)
    return short_code

def get_original_url(code):
    data = load_data()
    return data.get(code)
