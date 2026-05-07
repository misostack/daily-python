import yt_dlp


def download_youtube_short(url, output_path='.'):
    """
    Downloads a YouTube Short (or regular video) to the specified directory.
    """
    # Configuration options for yt-dlp
    ydl_opts = {
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        # Changed this line to force downloading the best pre-merged file
        'format': 'best[ext=mp4]',
        'quiet': False,
        'no_warnings': True
    }

    try:
        print(f"Starting download for: {url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nDownload completed successfully!")
    except yt_dlp.utils.DownloadError as e:
        print(
            f"\nDownload failed. Please check the URL or your connection. Error: {e}")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


# --- Example Usage ---
if __name__ == "__main__":
    # Replace this string with the actual URL of the YouTube Short
    # Example format: "https://www.youtube.com/shorts/XXXXXXXXXXX"
    short_url = input("Enter the YouTube Short URL: ")

    # You can change the output path if you want it saved to a specific folder
    download_youtube_short(short_url, output_path='./tmp')
