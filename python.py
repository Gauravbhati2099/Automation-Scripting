import requests
import pandas as pd

ORG_URL = "https://summerofcode.withgoogle.com/programs/2025/organizations"

def fetch_organizations(url):
    response = requests.get(url)
    print("Status Code:", response.status_code)
    print("Response Content:", response.text[:500])
    if response.status_code != 200:
        raise Exception(f"Failed to fetch data: {response.status_code}")
    try:
        return response.json()
    except Exception as e:
        print("Error parsing JSON:", e)
        return[]
def save_to_excel(orgs, filename = "gsoc_2025_organizations.xlsx"):
    data = []
    for org in orgs:
        data.append({
            'Name': org.get('name'),
            'Website': org.get('website_url'),
            'Topics': ','.join(org.get('topics',[])),
            'Tagline': org.get('tagline'),
            'Logo': org.get('logo_url')
        })
    df = pd.DataFrame(data)
    df.to_excel(filename,index = False)
    print(f"Saved {len(df)} organizations to {filename}")
if __name__ == "__main__":
    orgs_data = fetch_organizations(ORG_URL)
    save_to_excel(orgs_data)