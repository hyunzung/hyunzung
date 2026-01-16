import os
import subprocess
from pathlib import Path

def install_requirements():
    """필요한 패키지 설치"""
    print("필요한 패키지를 확인 중입니다...")
    try:
        import yt_dlp
        print("✓ yt-dlp 설치됨")
    except ImportError:
        print("yt-dlp를 설치하고 있습니다...")
        subprocess.check_call(["pip", "install", "yt-dlp"])
    
    # ffmpeg 확인
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        print("✓ ffmpeg 설치됨")
    except:
        print("\n⚠️ ffmpeg이 설치되어 있지 않습니다.")
        print("Chocolatey로 설치: choco install ffmpeg")
        print("또는 수동 설치: https://ffmpeg.org/download.html")
        print("설치 후 다시 시도해주세요.\n")
        return False
    return True

def download_video(url, output_path="downloads"):
    """동영상 다운로드"""
    try:
        import yt_dlp
    except ImportError:
        print("yt-dlp 설치 필요")
        return None
    
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    ydl_opts = {
        'format': 'best[ext=mp4]',
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'quiet': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"다운로드 중: {url}")
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            return filename
    except Exception as e:
        print(f"다운로드 오류: {e}")
        return None

def convert_video(input_path, output_format="mp4", output_path="converted"):
    """동영상 형식 변환"""
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    filename = Path(input_path).stem
    output_file = os.path.join(output_path, f"{filename}.{output_format}")
    
    try:
        print(f"변환 중: {input_path} -> {output_file}")
        command = [
            "ffmpeg",
            "-i", input_path,
            "-c:v", "libx264",
            "-preset", "medium",
            "-c:a", "aac",
            "-b:a", "128k",
            output_file,
            "-y"
        ]
        
        subprocess.run(command, check=True)
        print(f"✓ 변환 완료: {output_file}")
        return output_file
    except subprocess.CalledProcessError as e:
        print(f"변환 오류: {e}")
        return None

def main():
    print("=" * 50)
    print("동영상 변환 프로그램")
    print("=" * 50)
    
    # 요구사항 확인
    if not install_requirements():
        print("필수 프로그램 설치 후 다시 시도해주세요.")
        return
    
    while True:
        print("\n옵션을 선택하세요:")
        print("1. URL에서 동영상 다운로드 및 변환")
        print("2. 로컬 파일 변환")
        print("3. 종료")
        
        choice = input("선택 (1-3): ").strip()
        
        if choice == "1":
            url = input("동영상 URL을 입력하세요: ").strip()
            if url:
                # 다운로드
                video_file = download_video(url)
                if video_file:
                    # 변환
                    format_choice = input("변환 형식을 입력하세요 (mp4/avi/mkv) [기본값: mp4]: ").strip() or "mp4"
                    convert_video(video_file, format_choice)
        
        elif choice == "2":
            file_path = input("로컬 동영상 파일 경로를 입력하세요: ").strip()
            if os.path.exists(file_path):
                format_choice = input("변환 형식을 입력하세요 (mp4/avi/mkv) [기본값: mp4]: ").strip() or "mp4"
                convert_video(file_path, format_choice)
            else:
                print("파일을 찾을 수 없습니다.")
        
        elif choice == "3":
            print("프로그램을 종료합니다.")
            break
        
        else:
            print("잘못된 선택입니다.")

if __name__ == "__main__":
    main()
