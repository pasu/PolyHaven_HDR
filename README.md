# PolyHaven_HDR

A Python script to download and organize HDR textures from Poly Haven.

## Features

- Download HDRIs from Poly Haven API
- Multiple quality options (1k, 2k, 4k, 8k)
- Automatic preview image download
- Category-based organization

## How to Use

### 1. Download All HDRIs

Run the main script to download all available HDRIs:

```bash
python main.py
```

This will:
- Create a `./polyhaven_hdris` folder
- Download HDR files in your chosen quality
- Download preview PNG images
- Skip already downloaded files

### 2. Organize by Category

Use the category organizer to filter and organize HDRIs:

```bash
python category.py
```

Edit the `category_parameter` in `category.py` to filter by specific categories:
```python
category_parameter = "outdoor, pure skies, midday"  # Change this as needed
```
## Requirements

Install required dependencies:

```bash
pip install requests
```
## HDR Copyright

As far as I know, all HDRs from Poly Haven are [CC0](https://polyhaven.com/license), but it is better to check when using for commercial purposes.

This project is only a downloader for the resources - we do not have the copyright of these resources. All textures are provided by Poly Haven under their respective licenses.

## Disclaimer

This tool is for personal use. Please be respectful to Poly Haven's servers:
- Don't abuse the API
- Consider supporting Poly Haven if you use their resources commercially
- Support PolyHaven [contributions](https://polyhaven.com/about-contact)
