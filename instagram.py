import requests
import json
from config import INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_ACCOUNT_ID

def publish_post(caption, image_url=None):
    """
    Publish a post to Instagram using Meta Graph API.
    
    Args:
        caption (str): Post caption text
        image_url (str): URL of image to post (optional)
    
    Returns:
        dict: Response from Instagram API
    """
    
    if not image_url:
        image_url = "https://via.placeholder.com/1080x1080?text=Instagram+Post"
    
    # Step 1: Create media container
    url = f"https://graph.instagram.com/v19.0/{INSTAGRAM_ACCOUNT_ID}/media"
    
    media_data = {
        "image_url": image_url,
        "caption": caption,
        "access_token": INSTAGRAM_ACCESS_TOKEN
    }
    
    print(f"📤 Creating media container...")
    try:
        response = requests.post(url, data=media_data)
        creation_response = response.json()
        
        if "error" in creation_response:
            error_msg = creation_response['error']
            print(f"❌ Error creating media: {error_msg}")
            return {"error": error_msg}
        
        if response.status_code not in [200, 201]:
            print(f"❌ API returned status {response.status_code}: {creation_response}")
            return {"error": f"Status {response.status_code}: {creation_response}"}
        
        creation_id = creation_response.get("id")
        print(f"✅ Media created: {creation_id}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Request error: {e}")
        return {"error": str(e)}
    
    # Step 2: Publish the media
    publish_url = f"https://graph.instagram.com/v19.0/{INSTAGRAM_ACCOUNT_ID}/media_publish"
    
    publish_data = {
        "creation_id": creation_id,
        "access_token": INSTAGRAM_ACCESS_TOKEN
    }
    
    print(f"🚀 Publishing post...")
    try:
        publish_response = requests.post(publish_url, data=publish_data)
        publish_response.raise_for_status()
        final_response = publish_response.json()
        
        if "error" in final_response:
            print(f"❌ Error publishing: {final_response['error']}")
            return {"error": final_response['error']}
        
        print(f"✅ Post published successfully: {final_response.get('id')}")
        return final_response
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Request error: {e}")
        return {"error": str(e)}

def schedule_post(caption, image_url=None, scheduled_time=None):
    """
    Schedule a post for later publishing (Instagram API requirement).
    
    Args:
        caption (str): Post caption text
        image_url (str): URL of image to post (optional)
        scheduled_time (str): Scheduled publishing time (ISO 8601 format)
    
    Returns:
        dict: Response from Instagram API
    """
    
    if not image_url:
        image_url = "https://via.placeholder.com/1080x1080?text=Instagram+Post"
    
    url = f"https://graph.instagram.com/v19.0/{INSTAGRAM_ACCOUNT_ID}/media"
    
    media_data = {
        "image_url": image_url,
        "caption": caption,
        "access_token": INSTAGRAM_ACCESS_TOKEN
    }
    
    if scheduled_time:
        media_data["scheduled_publish_time"] = scheduled_time
    
    print(f"⏰ Creating scheduled post for {scheduled_time}...")
    response = requests.post(url, data=media_data)
    
    return response.json()

if __name__ == "__main__":
    # Test posting
    test_caption = "🚀 Test post from Instagram AI Poster!\n\n#testing #instagram #automation"
    result = publish_post(test_caption)
    print("\nResult:")
    print(json.dumps(result, indent=2))
