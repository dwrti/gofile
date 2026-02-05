import requests
import os

def upload_to_catbox(file_path):
    url = "https://catbox.moe/user/api.php"
    data = {
        "reqtype": "fileupload",
        "userhash": "" # اتركها فارغة للرفع كزائر، أو ضع الـ hash الخاص بك
    }
    
    with open(file_path, 'rb') as f:
        files = {'fileToUpload': f}
        response = requests.post(url, data=data, files=files)
        return response.text

def main():
    video_url = "https://abra--5e4bd524.api.cosmic-crab.buzz/f156c9e34b9b191a93ec53d5e1587ce27f3151ee/%D8%A3%D8%A8%D8%B7%D8%A7%D9%84%20%D8%A7%D9%84%D8%AF%D9%8A%D8%AC%D9%8A%D8%AA%D8%A7%D9%84%20%D8%B3%D8%A8%D9%8A%D8%B3%D8%AA%D9%88%D9%86%20265/07.mp4?api-key=8acbcf1e-732c-4574-a3bf-27e6a85b86f1&download=true&token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzAzODkxNjcsInJhdGUiOiI1TSIsInJvbGUiOiJmcmVlIiwic2Vzc2lvbklEIjoiTVRjMk9UQTROREF6T1h4T2QzZEJUa1pLVTFaR1pGUlRWbWhGVGpCNFZsVnJZM2xTUlhSTFZWWm9VbE5zWkZwWFJFMTVVekZSZWxWRlpGaFVSbHBYVkd4d1JsUkZiRkJTYTJoR1ZGWmFWbFpWYUVkV01FVTlmT1I0QXRnWXJGOUV3NU93bHl4Uy13Nk8xY0lPZjlfR2VnbjI3SFI5by1YRyIsImRvbWFpbiI6IndlYnRvci5pbyIsImFnZW50IjoiTW96aWxsYS81LjAgKE1hY2ludG9zaDsgSW50ZWwgTWFjIE9TIFggMTBfMTVfNykgQXBwbGVXZWJLaXQvNjA1LjEuMTUgKEtIVE1MLCBsaWtlIEdlY2tvKSBWZXJzaW9uLzE2LjYuMSBTYWZhcmkvNjA1LjEuMTUiLCJyZW1vdGVBZGRyZXNzIjoiMjAwMToxNmE0OjIwMzo3ZDE1OjUxNjI6ZmQwNzpmMGM0OmRiZGYifQ.tg53ntoHzoYEZ-_rawE_BiLeryr-RKEwJku7RkuQ6ew"
    filename = "video.mp4"

    print(f"جاري تحميل الفيديو...")
    r = requests.get(video_url, stream=True)
    if r.status_code == 200:
        with open(filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"جاري الرفع إلى Catbox...")
        catbox_url = upload_to_catbox(filename)
        print(f"تم الرفع بنجاح! الرابط هو: {catbox_url}")
        
        # تنظيف الملفات بعد الرفع
        os.remove(filename)
    else:
        print("فشل في تحميل الفيديو من الرابط الأصلي.")

if __name__ == "__main__":
    main()
