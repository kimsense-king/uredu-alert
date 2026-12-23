import json
import os
import urllib.request

TARGET_URL = (
    "https://uredu.gne.go.kr/uredu/st/sbsttTeacher/"
    "selectTeacherReqstCalendar.do?mi=9956&bbsId=3760"
)
WEBHOOK_URL = os.environ.get("GAS_WEBHOOK_URL", "")
TOKEN = os.environ.get("GAS_TOKEN", "")


def main():
    req = urllib.request.Request(
        TARGET_URL,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", errors="ignore")
            print(f"HTTP {status}, length={len(body)}")
    except Exception as e:
        print(f"Fetch failed: {e}")

    # 3단계 검증 전까지는 기존 alerts.json 유지
    alerts_path = "alerts.json"
    if not os.path.exists(alerts_path):
        with open(alerts_path, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
