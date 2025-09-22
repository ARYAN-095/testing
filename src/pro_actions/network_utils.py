"""
Network utilities and web scraping simulation.
"""
import time
import json
import random
from typing import List, Dict, Any, Optional
from urllib.parse import urljoin
import hashlib


class WebScraper:
    """A simulated web scraper for testing purposes."""
    
    def __init__(self, delay_range: tuple = (0.1, 0.5)):
        self.delay_range = delay_range
        self.scraped_data = []
        self.failed_requests = 0
        self.successful_requests = 0
    
    def simulate_http_request(self, url: str) -> Dict[str, Any]:
        """Simulate an HTTP request with random delays and failures."""
        # Simulate network delay
        delay = random.uniform(*self.delay_range)
        time.sleep(delay)
        
        # Simulate occasional failures
        if random.random() < 0.05:  # 5% failure rate
            self.failed_requests += 1
            raise ConnectionError(f"Failed to connect to {url}")
        
        self.successful_requests += 1
        
        # Generate fake response data
        response = {
            'url': url,
            'status_code': 200,
            'content_length': random.randint(1000, 50000),
            'response_time': delay,
            'headers': {
                'content-type': 'text/html',
                'server': 'nginx/1.18.0',
                'cache-control': 'max-age=3600'
            },
            'data': {
                'title': f"Page {hashlib.md5(url.encode()).hexdigest()[:8]}",
                'links': [f"https://example.com/page{i}" for i in range(random.randint(5, 20))],
                'text_content': f"This is sample content for {url}" * random.randint(10, 50)
            }
        }
        
        return response
    
    def scrape_urls(self, urls: List[str]) -> List[Dict[str, Any]]:
        """Scrape a list of URLs."""
        print(f"Scraping {len(urls)} URLs...")
        
        results = []
        
        for i, url in enumerate(urls):
            try:
                print(f"Scraping {i+1}/{len(urls)}: {url}")
                response = self.simulate_http_request(url)
                results.append(response)
                
            except ConnectionError as e:
                print(f"Error scraping {url}: {e}")
                results.append({
                    'url': url,
                    'error': str(e),
                    'status_code': 500
                })
        
        print(f"Scraping completed. Success: {self.successful_requests}, Failed: {self.failed_requests}")
        return results
    
    def analyze_scraped_data(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze the scraped data."""
        print("Analyzing scraped data...")
        
        total_content_length = 0
        total_links = 0
        response_times = []
        status_codes = {}
        
        for item in data:
            if 'content_length' in item:
                total_content_length += item['content_length']
            
            if 'data' in item and 'links' in item['data']:
                total_links += len(item['data']['links'])
            
            if 'response_time' in item:
                response_times.append(item['response_time'])
            
            status_code = item.get('status_code', 'unknown')
            status_codes[status_code] = status_codes.get(status_code, 0) + 1
        
        # Calculate statistics
        avg_response_time = sum(response_times) / len(response_times) if response_times else 0
        
        analysis = {
            'total_pages': len(data),
            'total_content_length': total_content_length,
            'total_links_found': total_links,
            'average_response_time': avg_response_time,
            'status_code_distribution': status_codes,
            'successful_requests': len([d for d in data if d.get('status_code') == 200]),
            'failed_requests': len([d for d in data if d.get('status_code') != 200])
        }
        
        # Add some processing delay
        time.sleep(1)
        
        return analysis


class NetworkTester:
    """Simulate network connectivity tests."""
    
    def __init__(self):
        self.test_results = []
    
    def ping_test(self, hosts: List[str], count: int = 4) -> Dict[str, Any]:
        """Simulate ping tests to multiple hosts."""
        print(f"Running ping tests to {len(hosts)} hosts...")
        
        results = {}
        
        for host in hosts:
            print(f"Pinging {host}...")
            
            ping_times = []
            packet_loss = 0
            
            for i in range(count):
                # Simulate ping with random latency
                if random.random() < 0.95:  # 95% success rate
                    latency = random.uniform(10, 100)  # 10-100ms
                    ping_times.append(latency)
                else:
                    packet_loss += 1
                
                # Add delay between pings
                time.sleep(0.2)
            
            if ping_times:
                avg_ping = sum(ping_times) / len(ping_times)
                min_ping = min(ping_times)
                max_ping = max(ping_times)
            else:
                avg_ping = min_ping = max_ping = 0
            
            results[host] = {
                'packets_sent': count,
                'packets_received': count - packet_loss,
                'packet_loss_percent': (packet_loss / count) * 100,
                'avg_ping_ms': avg_ping,
                'min_ping_ms': min_ping,
                'max_ping_ms': max_ping,
                'ping_times': ping_times
            }
        
        return results
    
    def bandwidth_test(self, test_duration: int = 10) -> Dict[str, float]:
        """Simulate a bandwidth test."""
        print(f"Running bandwidth test for {test_duration} seconds...")
        
        download_speeds = []
        upload_speeds = []
        
        for second in range(test_duration):
            # Simulate varying speeds
            download_speed = random.uniform(50, 100)  # Mbps
            upload_speed = random.uniform(20, 50)     # Mbps
            
            download_speeds.append(download_speed)
            upload_speeds.append(upload_speed)
            
            print(f"Second {second + 1}: Down={download_speed:.1f}Mbps, Up={upload_speed:.1f}Mbps")
            time.sleep(0.3)  # Reduced for CI
        
        return {
            'avg_download_mbps': sum(download_speeds) / len(download_speeds),
            'avg_upload_mbps': sum(upload_speeds) / len(upload_speeds),
            'max_download_mbps': max(download_speeds),
            'max_upload_mbps': max(upload_speeds),
            'min_download_mbps': min(download_speeds),
            'min_upload_mbps': min(upload_speeds)
        }


def run_network_operations():
    """Run comprehensive network operations."""
    print("Starting network operations...")
    
    # Initialize components
    scraper = WebScraper(delay_range=(0.1, 0.3))  # Faster for CI
    tester = NetworkTester()
    
    # Generate URLs to scrape
    urls = [f"https://example.com/page{i}" for i in range(20)]
    
    # Scrape URLs
    scraped_data = scraper.scrape_urls(urls)
    
    # Analyze scraped data
    analysis = scraper.analyze_scraped_data(scraped_data)
    
    # Run network tests
    hosts = ['google.com', 'github.com', 'stackoverflow.com', 'python.org']
    ping_results = tester.ping_test(hosts, count=3)  # Reduced for CI
    
    # Run bandwidth test
    bandwidth_results = tester.bandwidth_test(test_duration=5)  # Reduced for CI
    
    results = {
        'scraping_analysis': analysis,
        'ping_results': ping_results,
        'bandwidth_results': bandwidth_results,
        'total_operations': len(urls) + len(hosts) + 1
    }
    
    print("Network operations completed!")
    return results


if __name__ == "__main__":
    run_network_operations()