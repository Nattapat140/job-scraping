import os
from supabase import create_client, Client, ClientOptions

# client with 12-hours timeout
url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_PUBLISHABLE_KEY")
supabase: Client = create_client(
    url, 
    key,
    options=ClientOptions(
        postgrest_client_timeout=28800,
        storage_client_timeout=28800,
        schema="public",
    )
)

def check_and_scrape_item(item_id, item_title):
    # 2. Check if the item already exists (The "Stop" Condition)
    # We query the 'scraped_data' table looking for this specific ID
    response = supabase.table('scraped_data').select('id').eq('id', item_id).execute()
    
    # If the data list is not empty, it means we found the ID
    if len(response.data) > 0:
        print(f"Item {item_id} already exists. Skipping deep scrape.")
        return False # Tells your loop to stop or skip
    
    print(f"New item found: {item_title}. Initiating deep scrape...")
    
    # --- YOUR PLAYWRIGHT DEEP SCRAPE LOGIC GOES HERE ---
    # scraped_content = page.goto(...)
    
    # 3. Insert the new data into Supabase
    new_data = {
        "id": item_id,
        "title": item_title,
        "content": "The scraped content here..."
    }
    
    insert_response = supabase.table('scraped_data').insert(new_data).execute()
    print("Successfully saved to database!")
    return True