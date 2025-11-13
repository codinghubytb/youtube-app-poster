# YouTube Video Uploader

Python script to automatically upload videos to YouTube via the YouTube Data API v3.

## 📋 Prerequisites

- Python 3.7 or higher
- A Google account
- A Google Cloud project with YouTube Data API v3 enabled

## 🚀 Installation

### 1. Clone the project

```bash
git clone https://github.com/codinghubytb/youtube-app-poster.git
cd <project-folder>
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Google Cloud Setup

#### a) Create a Google Cloud project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable the **YouTube Data API v3**

#### b) Create OAuth 2.0 credentials

1. In Google Cloud Console, go to **APIs & Services** > **Credentials**
2. Click **Create Credentials** > **OAuth client ID**
3. Choose **Desktop app** as application type
4. Download the JSON credentials file
5. Rename it to `client_secrets.json` and place it in the project root

### 5. Project Configuration

```bash
cp config.example.py config.py
```

Modify `config.py` if needed (default values should work).

## 💻 Usage

### Basic example

```python
from src.upload import upload_video

# Upload a video
upload_video(
    file_path="my_video.mp4",
    title="My Video Title",
    description="My video description",
    tags=["tag1", "tag2", "tag3"],
    privacy="public"  # or "private" or "unlisted"
)
```

### Complete example script

Use the included `main.py`:

```bash
python main.py
```

Edit `main.py` to customize your upload:

```python
from src.upload import upload_video

if __name__ == "__main__":
    success = upload_video(
        file_path="path/to/video.mp4",
        title="My Awesome Title",
        description="This is my video description",
        tags=["python", "automation", "youtube"],
        category="22",  # 22 = People & Blogs
        privacy="unlisted"
    )
    
    if success:
        print("✅ Upload successful!")
    else:
        print("❌ Upload failed")
```

### YouTube Categories

Common category IDs:

- `1` - Film & Animation
- `10` - Music
- `17` - Sports
- `20` - Gaming
- `22` - People & Blogs (default)
- `23` - Comedy
- `24` - Entertainment
- `25` - News & Politics
- `26` - Howto & Style
- `27` - Education
- `28` - Science & Technology

## 🔐 First Authentication

On first run:

1. A browser window will open
2. Log in with your Google account
3. Authorize the application to access your YouTube channel
4. A `token.pickle` file will be created for future use

⚠️ **Important**: Never share your `client_secrets.json` and `token.pickle` files!

## 📁 Project Structure

```
.
├── src/
│   └── upload.py          # Main upload script
├── main.py                # Example usage script
├── config.py              # Configuration (not versioned)
├── config.example.py      # Configuration template
├── requirements.txt       # Python dependencies
├── .gitignore            # Files to ignore
├── README.md             # This file
├── client_secrets.json   # OAuth credentials (not versioned)
└── token.pickle          # Auth token (not versioned)
```

## ⚠️ Limitations

- **YouTube Quota**: The YouTube API has daily limits (approximately 10,000 units/day)
- One upload = approximately 1,600 units
- This means about 6 uploads per day for a free account

## 🐛 Troubleshooting

### "The file token.pickle is missing"
Delete `token.pickle` and re-authenticate.

### "Access Not Configured"
Check that YouTube Data API v3 is enabled in Google Cloud Console.

### "Invalid grant"
Your token has expired. Delete `token.pickle` and re-authenticate.

### Upload errors
- Check that the video file exists
- Check the video format (MP4 recommended)
- Check your API quota
