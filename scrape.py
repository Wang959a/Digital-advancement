#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
松江数字政务每日简报 - 数据抓取脚本
自动抓取国家数据局、上海市数据局、各区数据局等相关动态
"""

import json
import re
import requests
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
import urllib.parse

# 设置请求头
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
}


def get_page_content(url, timeout=10):
    """获取网页内容"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        response.encoding = 'utf-8'
        return response.text
    except Exception as e:
        print(f"获取页面失败 {url}: {e}")
        return None


def scrape_national_data_bureau():
    """抓取国家数据局动态"""
    news_list = []
    base_url = "https://www.nda.gov.cn"

    # 国家数据局官网
    urls = [
        f"{base_url}/xwdt/index.html",
        f"{base_url}/news/index.html",
    ]

    for url in urls:
        content = get_page_content(url)
        if content:
            soup = BeautifulSoup(content, 'html.parser')

            # 查找新闻列表
            articles = soup.select('ul.news-list li, div.article-list a, div.news-item a')

            for article in articles[:5]:
                try:
                    title_elem = article.select_one('a, .title, .news-title')
                    if not title_elem:
                        continue

                    title = title_elem.get_text(strip=True)
                    if not title:
                        continue

                    link = title_elem.get('href', '')
                    if link and not link.startswith('http'):
                        link = base_url + link

                    # 提取日期
                    date_elem = article.select_one('.date, .time, span')
                    date_text = date_elem.get_text(strip=True) if date_elem else ''

                    news_list.append({
                        'title': title,
                        'url': link,
                        'date': extract_date(date_text),
                        'source': '国家数据局',
                        'category': 'national'
                    })
                except Exception as e:
                    continue

    return news_list[:5]


def scrape_shanghai_data_bureau():
    """抓取上海市数据局动态"""
    news_list = []
    base_url = "https://www.shanghai.gov.cn"

    urls = [
        f"{base_url}/nw2405/",
    ]

    for url in urls:
        content = get_page_content(url)
        if content:
            soup = BeautifulSoup(content, 'html.parser')

            articles = soup.select('div.article-list a, ul.news-list li a, a[href*="data"]')

            for article in articles[:5]:
                try:
                    title = article.get_text(strip=True)
                    if not title or len(title) < 5:
                        continue

                    link = article.get('href', '')
                    if link and not link.startswith('http'):
                        link = base_url + link

                    news_list.append({
                        'title': title,
                        'url': link,
                        'date': datetime.now().strftime('%Y-%m-%d'),
                        'source': '上海市数据局',
                        'category': 'shanghai'
                    })
                except Exception as e:
                    continue

    return news_list[:5]


def scrape_district_data_bureau(district_name, base_url):
    """抓取各区数据局动态"""
    news_list = []

    content = get_page_content(base_url)
    if content:
        soup = BeautifulSoup(content, 'html.parser')

        articles = soup.select('div.article-list a, ul.news-list li a, a[href*="sj"]')

        for article in articles[:3]:
            try:
                title = article.get_text(strip=True)
                if not title or len(title) < 5:
                    continue

                link = article.get('href', '')
                if link and not link.startswith('http'):
                    link = base_url + link

                news_list.append({
                    'title': title,
                    'url': link,
                    'date': datetime.now().strftime('%Y-%m-%d'),
                    'source': f'{district_name}数据局',
                    'category': 'districts'
                })
            except Exception as e:
                continue

    return news_list[:3]


def scrape_digital_global_news():
    """抓取数字出海相关新闻"""
    news_list = []

    # 搜索数字出海相关关键词
    keywords = ['数字出海', '跨境电商', '数据跨境', '数字贸易', 'RCEP']
    search_urls = [
        f"https://www.baidu.com/s?wd={urllib.parse.quote('数字出海')}&rn=10",
        f"https://www.baidu.com/s?wd={urllib.parse.quote('跨境电商')}&rn=10",
    ]

    for url in search_urls:
        content = get_page_content(url)
        if content:
            soup = BeautifulSoup(content, 'html.parser')

            result_items = soup.select('div.result, div.c-container')

            for item in result_items[:5]:
                try:
                    title_elem = item.select_one('h3 a, .c-title a')
                    if not title_elem:
                        continue

                    title = title_elem.get_text(strip=True)
                    if not title or len(title) < 10:
                        continue

                    link = title_elem.get('href', '')

                    news_list.append({
                        'title': title,
                        'url': link,
                        'date': datetime.now().strftime('%Y-%m-%d'),
                        'source': '综合',
                        'category': 'digital_global'
                    })
                except Exception as e:
                    continue

    return news_list[:8]


def scrape_songjiang_news():
    """抓取松江区要闻"""
    news_list = []
    base_url = "https://www.songjiang.gov.cn"

    urls = [
        f"{base_url}/xwzx/",
        f"{base_url}/news/",
    ]

    for url in urls:
        content = get_page_content(url)
        if content:
            soup = BeautifulSoup(content, 'html.parser')

            articles = soup.select('div.article-list a, ul.news-list li a, div.news-item a')

            for article in articles[:8]:
                try:
                    title = article.get_text(strip=True)
                    if not title or len(title) < 5:
                        continue

                    link = article.get('href', '')
                    if link and not link.startswith('http'):
                        link = base_url + link

                    news_list.append({
                        'title': title,
                        'url': link,
                        'date': datetime.now().strftime('%Y-%m-%d'),
                        'source': '松江区',
                        'category': 'songjiang'
                    })
                except Exception as e:
                    continue

    return news_list[:10]


def extract_date(date_text):
    """提取日期"""
    if not date_text:
        return datetime.now().strftime('%Y-%m-%d')

    # 尝试匹配日期格式
    patterns = [
        r'(\d{4})-(\d{1,2})-(\d{1,2})',
        r'(\d{4})/(\d{1,2})/(\d{1,2})',
        r'(\d{4})年(\d{1,2})月(\d{1,2})日',
    ]

    for pattern in patterns:
        match = re.search(pattern, date_text)
        if match:
            return f"{match.group(1)}-{match.group(2).zfill(2)}-{match.group(3).zfill(2)}"

    return datetime.now().strftime('%Y-%m-%d')


def generate_strategy_recommendation(news_list):
    """生成松江数字出海思路推荐"""

    # 基于抓取的新闻动态生成思路
    recommendations = {
        '关联动态': '根据近期数据跨境流动试点扩容政策，结合松江产业特色',
        '产业结合点': [
            {
                'name': 'G60科创走廊',
                'description': '依托长三角G60科创走廊建设，推动松江集成电路、人工智能企业数据跨境流动'
            },
            {
                'name': '工业互联网',
                'description': '发挥松江工业互联网标识解析节点优势，拓展跨境工业数据应用场景'
            },
            {
                'name': '智能制造',
                'description': '结合松江智能制造产业基础，推动制造企业数字化出海'
            }
        ],
        '推荐策略': [
            {
                'title': '建设数据跨境服务载体',
                'content': '依托临港松江科技城，打造数据跨境流动综合服务中心'
            },
            {
                'title': '培育数字出海企业梯队',
                'content': '筛选区内重点数字经济企业，编制数字出海企业白名单'
            },
            {
                'title': '搭建国际合作交流平台',
                'content': '举办松江数字经济国际合作论坛，对接RCEP、一带一路机遇'
            }
        ]
    }

    return recommendations


def save_data(data):
    """保存数据到JSON文件"""
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, ensure_ascii=False, indent=2, fp=f)
    print(f"数据已保存到 data.json")


def main():
    """主函数"""
    print("开始抓取数据...")

    # 抓取各板块数据
    data = {
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'bureau_dynamics': {
            'national': scrape_national_data_bureau(),
            'shanghai': scrape_shanghai_data_bureau(),
            'districts': []
        },
        'digital_global': {
            'news': scrape_digital_global_news(),
            'strategy': generate_strategy_recommendation([])
        },
        'songjiang': {
            'news': scrape_songjiang_news()
        }
    }

    # 抓取各区数据
    districts = [
        ('浦东新区', 'https://www.pudong.gov.cn/zwgk/sjj/'),
        ('黄浦区', 'https://www.shhuangpu.gov.cn/xxgk/'),
        ('静安区', 'https://www.jingan.gov.cn/'),
        ('徐汇区', 'https://www.xuhui.gov.cn/'),
        ('长宁区', 'https://www.shcn.gov.cn/shuju/'),
        ('普陀区', 'https://www.shpt.gov.cn/'),
        ('虹口区', 'https://www.hongkou.gov.cn/'),
        ('杨浦区', 'https://www.shyp.gov.cn/'),
        ('宝山区', 'https://www.shbsq.gov.cn/'),
        ('闵行区', 'https://www.shmh.gov.cn/'),
        ('嘉定区', 'https://www.jiading.gov.cn/'),
        ('金山区', 'https://www.jinshan.gov.cn/'),
        ('松江区', 'https://www.songjiang.gov.cn/'),
        ('青浦区', 'https://www.shqp.gov.cn/'),
        ('奉贤区', 'https://www.fengxian.gov.cn/'),
        ('崇明区', 'https://www.shcm.gov.cn/'),
    ]

    for name, url in districts:
        try:
            district_news = scrape_district_data_bureau(name, url)
            data['bureau_dynamics']['districts'].extend(district_news)
        except Exception as e:
            print(f"抓取{name}数据失败: {e}")

    # 保存数据
    save_data(data)

    print(f"抓取完成！共获取 {len(data['bureau_dynamics']['national'])} 条国家数据局动态，"
          f"{len(data['bureau_dynamics']['shanghai'])} 条上海市数据局动态，"
          f"{len(data['bureau_dynamics']['districts'])} 条各区数据局动态，"
          f"{len(data['digital_global']['news'])} 条数字出海动态，"
          f"{len(data['songjiang']['news'])} 条松江要闻")


if __name__ == '__main__':
    main()
