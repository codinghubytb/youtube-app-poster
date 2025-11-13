"""
Main script to upload videos to YouTube
"""
from src.upload import upload_video

def main():
    """
    Upload a video to YouTube with custom parameters
    """
    # Video file path
    video_path = "path/to/your/video.mp4"
    
    # Video metadata
    title = "My Awesome Video Title"
    description = """
    This is a detailed description of my video.
    
    You can add multiple lines, links, and formatting here.
    
    Subscribe for more content!
    """
    
    tags = [
        "python",
        "automation",
        "youtube",
        "tutorial",
        "programming"
    ]
    
    # Category IDs:
    # 1=Film & Animation, 10=Music, 17=Sports, 20=Gaming,
    # 22=People & Blogs, 23=Comedy, 24=Entertainment,
    # 25=News & Politics, 26=Howto & Style, 27=Education,
    # 28=Science & Technology
    category = "28"  # Science & Technology
    
    # Privacy status: "public", "private", or "unlisted"
    privacy = "unlisted"
    
    # Upload the video
    print(f"Uploading video: {video_path}")
    print(f"Title: {title}")
    print(f"Privacy: {privacy}\n")
    
    success = upload_video(
        file_path=video_path,
        title=title,
        description=description,
        tags=tags,
        category=category,
        privacy=privacy
    )
    
    if success:
        print("\n✅ Video uploaded successfully!")
    else:
        print("\n❌ Upload failed. Check the error messages above.")

if __name__ == "__main__":
    main()