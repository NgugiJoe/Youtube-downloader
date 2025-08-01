import yt_dlp

def video_downloader(url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        # Save files in a folder named after the playlist, with index and title
        'outtmpl': ' %(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'concurrent_fragments': 10,  # Download multiple fragments simultaneously
        'limit_rate': None,  # No rate limiting
        'no_cache_dir': True,  # Disable caching
        'keepvideo': False,  # Delete video after conversion
        'ignoreerrors': True,  # Continue downloading even if some videos fail
        'playlistreverse': False,  # Download in original order
        'noplaylist': False,  # Explicitly enable playlist downloading
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
            print("Download completed")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example: Single video URL
    video_url = 'https://www.youtube.com/watch?v=HHo1g9ihhPM'
    video_downloader(video_url)