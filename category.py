import json
import shutil
import os
from pathlib import Path

# Configuration
source_folder = "./polyhaven_hdris"
json_file_path = "./assets.json"  # Your JSON file path
category_parameter = "outdoor, pure skies, midday"  # Change this to any category you want to filter

def organize_hdris_by_category(json_data, source_dir, target_category):
    """
    Organize HDR files by copying them to category-specific folders
    """
    # Parse and clean categories
    required_categories = [cat.strip().lower() for cat in category_parameter.split(",")]
    
    # Create folder name from all categories
    folder_name = "_and_".join(required_categories)
    category_folder = os.path.join(source_dir, folder_name)
    os.makedirs(category_folder, exist_ok=True)
    
    moved_count = 0
    
    # Iterate through all assets in JSON data
    for hdr_id, asset_data in json_data.items():
        asset_categories = asset_data.get('categories', [])
        
        # Check if asset has ALL required categories
        if all(cat in asset_categories for cat in required_categories):
            print(f"✓ Match found: {hdr_id}")
            # Look for HDR files with this ID in the source folder
            hdr_pattern = f"{hdr_id}_*.hdr"
            
            # Find all matching HDR files
            for file in Path(source_dir).glob(hdr_pattern):
                try:
                    if not file.exists():
                        print(f"⚠️ Source file doesn't exist: {file.name}")
                        continue

                    # Copy HDR file to category folder
                    shutil.copy2(file, category_folder)
                    print(f"✓ Copied: {file.name} -> {target_category}/")
                    moved_count += 1
                except Exception as e:
                    print(f"✗ Failed to copy {file.name}: {e}")
    
    print(f"\n🎉 Organized {moved_count} HDR files into '{target_category}' folder")

# Load your JSON data
try:
    with open(json_file_path, 'r') as f:
        data = json.load(f)
    
    # Organize files
    organize_hdris_by_category(data, source_folder, category_parameter)
    
except FileNotFoundError:
    print(f"❌ JSON file not found: {json_file_path}")
except json.JSONDecodeError:
    print(f"❌ Invalid JSON file: {json_file_path}")