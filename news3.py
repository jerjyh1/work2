import requests
from bs4 import BeautifulSoup

# 1. 目標網址: iThome 的最新新聞頁面
url = "https://www.ithome.com.tw/news"

# 2. 設定 Header (模擬瀏覽器, 避免被網站阻擋)
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) \
    AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

try:
    # 3. 發送請求取得網頁原始碼
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'  # 確保中文不亂碼

    if response.status_code == 200:
        # 4. 使用 BeautifulSoup 解析 HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 5. 觀察 iThome 結構: 新聞通常包在 class 為 'view-content' 的 div 內
        # 每一則新聞通常是一個 div 區塊
        items = soup.find_all('div', class_='item')

        print(f"--- 成功抓取 iThome 最新新聞 (共 {len(items)} 則) ---\n")

        for item in items:
            # 抓取標題 (通常在 <a> 標籤內)
            title_tag = item.find('p', class_='title')
            if title_tag:
                title = title_tag.get_text().strip()
                link = "https://www.ithome.com.tw" + title_tag.find('a')['href']

                # 抓取日期 (通常在 class 為 'created' 的 span 內)
                date_tag = item.find('p', class_='post-at')
                date = date_tag.get_text().strip() if date_tag else "未知日期"

                print(f"日期: {date}")
                print(f"標題: {title}")
                print(f"連結: {link}")
                print("-" * 50)
    else:
        print(f"請求失敗, 錯誤碼: {response.status_code}")

except Exception as e:
    print(f"發生錯誤: {e}")