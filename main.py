import requests
import json
import os
import time

# Create download directory
download_folder = "./polyhaven_hdris"
os.makedirs(download_folder, exist_ok=True)

# Get assets from Poly Haven API
url = 'https://api.polyhaven.com/assets?t=hdris'
r = requests.get(url)

fileformat = "hdr"
# ["1k","2k","4k","8k", ...]
qualitytest = "2k"
data = json.loads(r.content)

def download_file(url, filename, folder=download_folder):
    """Download a file with error handling and progress tracking"""
    try:
        local_path = os.path.join(folder, filename)
        
        # Skip if file already exists
        if os.path.exists(local_path):
            print(f"  ✓ Already exists: {filename}")
            return True
            
        print(f"  Downloading: {filename}")
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()
        
        # Download file
        with open(local_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        
        print(f"  ✓ Finished: {filename}")
        return True
        
    except Exception as e:
        print(f"  ✗ Failed to download {filename}: {e}")
        return False

# Download each HDRI
for hdriname in data.keys():
    print(f"\nDownloading: {hdriname}")
    
    # HDRI file URL
    hdr_url = f"https://dl.polyhaven.org/file/ph-assets/HDRIs/{fileformat}/{qualitytest}/{hdriname}_{qualitytest}.{fileformat}"
    hdr_filename = f"{hdriname}_{qualitytest}.{fileformat}"
    
    # Preview image URL
    prev_url = f"https://cdn.polyhaven.com/asset_img/primary/{hdriname}.png"
    prev_filename = f"{hdriname}_preview.png"
    
    # Download both files
    download_file(hdr_url, hdr_filename)
    download_file(prev_url, prev_filename)
    
    print(f"Finished downloading {hdriname}")
    time.sleep(0.5)  # Small delay to be polite to the server

print(f"\nAll downloads complete! Files saved to: {os.path.abspath(download_folder)}")