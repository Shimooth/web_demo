#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script to analyze the target website structure and content
"""
import requests
from bs4 import BeautifulSoup
import urllib3
import json

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Target pages
pages = {
    '首页': 'https://sp.njtech.edu.cn/index.htm',
    '园区概况': 'https://sp.njtech.edu.cn/yqgk.htm',
    '园区新闻': 'https://sp.njtech.edu.cn/yqxw.htm',
    '创新创业': 'https://sp.njtech.edu.cn/cxcy.htm',
    '企业服务': 'https://sp.njtech.edu.cn/qyfw.htm',
    '服务平台': 'https://sp.njtech.edu.cn/fwpt.htm',
    '离岸创新': 'https://sp.njtech.edu.cn/lacx.htm',
    '园区党建': 'https://sp.njtech.edu.cn/yqdj.htm',
    '政策法规': 'https://sp.njtech.edu.cn/zcfg.htm',
    '资料下载': 'https://sp.njtech.edu.cn/zlxz.htm',
    '联系我们': 'https://sp.njtech.edu.cn/lxwm.htm',
}

def analyze_page(url, name):
    """Analyze a single page"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, verify=False, headers=headers, timeout=10)
        response.encoding = 'utf-8'

        soup = BeautifulSoup(response.content, 'html.parser')

        print(f"\n{'='*60}")
        print(f"Page: {name}")
        print(f"URL: {url}")
        print(f"{'='*60}")

        # Get title
        title = soup.find('title')
        print(f"\nTitle: {title.string if title else 'N/A'}")

        # Get navigation
        print("\n--- Navigation ---")
        nav_links = soup.find_all('a', limit=20)
        for link in nav_links:
            text = link.get_text(strip=True)
            href = link.get('href', '')
            if text and len(text) > 1 and len(text) < 20:
                print(f"  • {text}: {href}")

        # Get main content structure
        print("\n--- Main Content Structure ---")

        # Look for common container elements
        containers = soup.find_all(['div', 'section', 'main'], class_=True, limit=15)
        for container in containers:
            classes = ' '.join(container.get('class', []))
            if classes:
                print(f"  Container: {container.name}.{classes[:50]}")

        # Get CSS files
        print("\n--- CSS Files ---")
        css_links = soup.find_all('link', rel='stylesheet')
        for css in css_links:
            href = css.get('href', '')
            print(f"  • {href}")

        # Get JS files
        print("\n--- JavaScript Files ---")
        js_scripts = soup.find_all('script', src=True)
        for js in js_scripts:
            src = js.get('src', '')
            print(f"  • {src}")

        # Get images
        print("\n--- Images (first 10) ---")
        images = soup.find_all('img', limit=10)
        for img in images:
            src = img.get('src', '')
            alt = img.get('alt', '')
            print(f"  • {src} (alt: {alt})")

        # Get inline styles and color info
        print("\n--- Style Information ---")
        style_tags = soup.find_all('style', limit=3)
        for style in style_tags:
            if style.string:
                content = style.string[:300]
                print(f"  {content}...")

        return {
            'name': name,
            'url': url,
            'title': title.string if title else '',
            'html_length': len(response.text),
            'success': True
        }

    except Exception as e:
        print(f"\n[ERROR] Failed to fetch {name}: {str(e)}")
        return {
            'name': name,
            'url': url,
            'success': False,
            'error': str(e)
        }

def main():
    print("="*60)
    print("Website Structure Analysis")
    print("Target: 南京工业大学科技园")
    print("="*60)

    results = []

    # Analyze homepage first with more details
    print("\n\n### ANALYZING HOMEPAGE IN DETAIL ###")
    homepage_url = pages['首页']
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(homepage_url, verify=False, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.content, 'html.parser')

        # Save the full HTML for reference
        with open('homepage_source.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())
        print("\n✓ Saved full HTML to homepage_source.html")

    except Exception as e:
        print(f"[ERROR] Could not save homepage HTML: {e}")

    # Analyze all pages
    for name, url in pages.items():
        result = analyze_page(url, name)
        results.append(result)

    # Summary
    print("\n\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    successful = sum(1 for r in results if r['success'])
    print(f"Successfully analyzed: {successful}/{len(results)} pages")
    print("\nPages:")
    for result in results:
        status = "✓" if result['success'] else "✗"
        print(f"  {status} {result['name']}")

if __name__ == '__main__':
    main()
