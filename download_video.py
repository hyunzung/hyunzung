import os
import sys

try:
    import yt_dlp
except ImportError:
    print("yt-dlp를 설치하고 있습니다...")
    os.system("py -m pip install yt-dlp -q")
    import yt_dlp

def download_video(url, output_path="downloads"):
    """동영상 다운로드"""
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    ydl_opts = {
        'format': 'best[ext=mp4]',
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'quiet': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\n📥 다운로드 중: {url}")
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            print(f"✓ 다운로드 완료!")
            print(f"📁 저장 위치: {os.path.abspath(filename)}")
            return filename
    except Exception as e:
        print(f"❌ 다운로드 오류: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = "https://youtu.be/IUxi1Fb7Qp0"
    
    download_video(url)
