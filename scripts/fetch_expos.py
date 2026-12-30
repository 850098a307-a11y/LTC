import json
from datetime import datetime
from pathlib import Path

def fetch_expos():
    # 可在此擴充真實爬蟲邏輯（例如 requests + BeautifulSoup 抓取各展覽公告）
    return [
        {
            "id": 1,
            "title": "ATLife 臺灣輔具暨長期照護大展",
            "date": "2027-05-14 ~ 2027-05-17",
            "month": "05",
            "location": "台北南港展覽館 1 館",
            "region": "domestic",
            "categories": ["輔具", "長照", "智慧醫療"],
            "description": "台灣最具代表性的輔具與長期照護專業展覽，展示最新行動輔具、智慧照護與居家無障礙方案。",
            "url": "https://www.chanchao.com.tw/ATLife/"
        },
        {
            "id": 2,
            "title": "台灣醫療科技展 (Healthcare+ Expo Taiwan)",
            "date": "2027-12-02 ~ 2027-12-05",
            "month": "12",
            "location": "台北南港展覽館 1 館",
            "region": "domestic",
            "categories": ["智慧醫療", "遠距醫療", "長照"],
            "description": "串聯醫院、ICT 與生醫產業，聚焦 AI 智慧醫療、遠距監測、精準健康與數位轉型。",
            "url": "https://expo.taiwan-healthcare.org/"
        },
        {
            "id": 3,
            "title": "MEDICA 德國杜塞道夫醫療器材展",
            "date": "2027-11-15 ~ 2027-11-18",
            "month": "11",
            "location": "德國杜塞道夫展覽中心",
            "region": "international",
            "categories": ["智慧醫療", "遠距醫療", "輔具"],
            "description": "全球規模最大的醫療器材與數位健康展會，涵蓋遠距醫療設備、復健輔具與智慧醫院系統。",
            "url": "https://www.medica-tradefair.com/"
        },
        {
            "id": 4,
            "title": "H.C.R. 日本國際福祉機器展",
            "date": "2027-10-06 ~ 2027-10-08",
            "month": "10",
            "location": "東京國際展示場 (Tokyo Big Sight)",
            "region": "international",
            "categories": ["輔具", "長照"],
            "description": "亞洲最大規模的福祉輔具與高齡照護展覽，匯集全球最新介護機器人與無障礙生活用品。",
            "url": "https://www.hcr.or.jp/"
        }
    ]

def main():
    output = {
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "expos": fetch_expos()
    }
    Path("data.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    print("data.json updated successfully.")

if __name__ == "__main__":
    main()
