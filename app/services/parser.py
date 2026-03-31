import re

def fix_amount(amount_str):
    amount_str = amount_str.replace("?", "").strip()
    amount = float(amount_str)

    if amount > 200:
        amount = float(str(amount)[1:])

    return round(amount, 2)


def extract_earnings(text):
    entries = []

    matches = re.findall(
        r'([A-Za-z\'\s]+?)\s(\d+\.\d{2})\s(\d{1,2}[:\.]\d{2}\s?(?:am|pm))',
        text
    )

    for name, amount, time in matches:
        name = name.replace("Cash Collected", "").replace("Fo", "").strip()

        if len(name) < 3:
            continue

        entries.append({
            "restaurant": name,
            "amount": fix_amount(amount),
            "time": time.replace(" ", "")
        })

    return entries


def extract_general(text):
    data = {}

    # 🔥 Extract all name-like patterns
    name_matches = re.findall(r'[A-Z][a-z]+ [A-Z][a-z]+', text)

    blacklist = [
        "Essential Services",
        "Food Delivery",
        "Delivery Partner",
        "Active Valid",
        "Valid On",
        "Phone Number",
        "Vehicle Number"
    ]

    # 🔥 Prefer names near ID (best heuristic)
    id_match = re.search(r'[A-Z]{2}\d{6,}', text)

    selected_name = None

    if id_match:
        id_index = id_match.start()

        for name in name_matches:
            if name in blacklist:
                continue

            name_index = text.find(name)

            # pick name closest ABOVE ID
            if name_index < id_index:
                selected_name = name

    # fallback (if nothing found)
    if not selected_name:
        for name in name_matches:
            if name not in blacklist:
                selected_name = name
                break

    if selected_name:
        data["name"] = selected_name

    # 🔹 Phone number
    phone_match = re.findall(r'\b\d{10}\b', text)
    if phone_match:
        data["phone"] = phone_match[0]

    # 🔹 ID
    if id_match:
        data["id"] = id_match.group()

    # 🔹 License
    license_match = re.findall(r'\b\d{10,}\b', text)
    if license_match:
        data["license"] = license_match[-1]

    return data



def extract_data(text):
    entries = extract_earnings(text)

    # 🔥 If earnings found → return that
    if entries:
        return {"type": "earnings", "entries": entries}

    # 🔥 Else → return general data
    general = extract_general(text)
    return {"type": "profile", "data": general}