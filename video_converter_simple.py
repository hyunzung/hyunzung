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
        subprocess.check_call(["py", "-m", "pip", "install", "yt-dlp"])
    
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
            print(f"\n📥 다운로드 중: {url}")
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            print(f"✓ 다운로드 완료: {filename}")
            return filename
    except Exception as e:
        print(f"❌ 다운로드 오류: {e}")
        return None

def convert_video(input_path, output_format="mp4", output_path="converted"):
    """동영상 형식 변환 (ffmpeg 필요)"""
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    filename = Path(input_path).stem
    output_file = os.path.join(output_path, f"{filename}.{output_format}")
    
    try:
        print(f"\n🎬 변환 중: {input_path} -> {output_file}")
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
    except FileNotFoundError:
        print("❌ ffmpeg이 설치되어 있지 않습니다.")
        print("설치 방법:")
        print("  1. https://ffmpeg.org/download.html에서 다운로드")
        print("  2. 시스템 PATH에 추가")
        return None
    except subprocess.CalledProcessError as e:
        print(f"❌ 변환 오류: {e}")
        return None

def main():
    print("=" * 50)
    print("동영상 변환 프로그램")
    print("=" * 50)
    
    # 요구사항 확인
    install_requirements()
    
    while True:
        print("\n📌 옵션을 선택하세요:")
        print("1️⃣  URL에서 동영상 다운로드")
        print("2️⃣  다운로드한 동영상 변환 (ffmpeg 필요)")
        print("3️⃣  로컬 파일 변환 (ffmpeg 필요)")
        print("4️⃣  종료")
        
        choice = input("\n선택 (1-4): ").strip()
        
        if choice == "1":
            url = input("\n🔗 동영상 URL을 입력하세요: ").strip()
            if url:
                video_file = download_video(url)
                if video_file:
                    print(f"\n저장 위치: {os.path.abspath(video_file)}")
        
        elif choice == "2":
            try:
                import_path = input("\n📂 다운로드 폴더 경로 (기본값: downloads): ").strip() or "downloads"
                files = [f for f in os.listdir(import_path) if f.endswith(('.mp4', '.avi', '.mkv', '.mov'))]
                
                if not files:
                    print(f"❌ {import_path} 폴더에 동영상 파일이 없습니다.")
                    continue
                
                print(f"\n📹 이용 가능한 파일:")
                for i, file in enumerate(files, 1):
                    print(f"  {i}. {file}")
                
                file_num = int(input("\n파일 번호를 선택하세요: ")) - 1
                file_path = os.path.join(import_path, files[file_num])
                
                format_choice = input("변환 형식을 입력하세요 (mp4/avi/mkv) [기본값: mp4]: ").strip() or "mp4"
                convert_video(file_path, format_choice)
            except (ValueError, IndexError):
                print("❌ 잘못된 입력입니다.")
        
        elif choice == "3":
            file_path = input("\n📁 로컬 동영상 파일 경로를 입력하세요: ").strip()
            if os.path.exists(file_path):
                format_choice = input("변환 형식을 입력하세요 (mp4/avi/mkv) [기본값: mp4]: ").strip() or "mp4"
                convert_video(file_path, format_choice)
            else:
                print("❌ 파일을 찾을 수 없습니다.")
        
        elif choice == "4":
            print("\n👋 프로그램을 종료합니다.")
            break
        
        else:
            print("❌ 잘못된 선택입니다.")

if __name__ == "__main__":
    main()
