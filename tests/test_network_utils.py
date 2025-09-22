"""
Test network utilities module.
"""
import pytest
import time
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pro_actions.network_utils import WebScraper, NetworkTester, run_network_operations


class TestWebScraper:
    """Test cases for WebScraper class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.scraper = WebScraper(delay_range=(0.01, 0.05))  # Faster for tests
    
    def test_initialization(self):
        """Test scraper initialization."""
        assert self.scraper.delay_range == (0.01, 0.05)
        assert self.scraper.scraped_data == []
        assert self.scraper.failed_requests == 0
        assert self.scraper.successful_requests == 0
    
    def test_simulate_http_request_success(self):
        """Test successful HTTP request simulation."""
        url = "https://example.com/test"
        
        # Most requests should succeed
        success_count = 0
        total_attempts = 10
        
        for _ in range(total_attempts):
            try:
                response = self.scraper.simulate_http_request(url)
                success_count += 1
                
                # Check response structure
                assert isinstance(response, dict)
                assert 'url' in response
                assert 'status_code' in response
                assert 'content_length' in response
                assert 'response_time' in response
                assert 'headers' in response
                assert 'data' in response
                
                assert response['url'] == url
                assert response['status_code'] == 200
                assert response['content_length'] > 0
                assert response['response_time'] > 0
                
            except ConnectionError:
                # Some failures are expected
                pass
        
        # Should have mostly successes
        assert success_count >= 7  # At least 70% success rate
    
    def test_scrape_urls(self):
        """Test scraping multiple URLs."""
        urls = [
            "https://example.com/page1",
            "https://example.com/page2",
            "https://example.com/page3"
        ]
        
        results = self.scraper.scrape_urls(urls)
        
        assert len(results) == len(urls)
        
        for i, result in enumerate(results):
            assert isinstance(result, dict)
            assert 'url' in result
            assert result['url'] == urls[i]
            
            # Should have either success or error info
            assert 'status_code' in result
    
    def test_analyze_scraped_data(self):
        """Test scraped data analysis."""
        # Create mock scraped data
        mock_data = [
            {
                'url': 'https://example.com/1',
                'status_code': 200,
                'content_length': 5000,
                'response_time': 0.5,
                'data': {'links': ['link1', 'link2', 'link3']}
            },
            {
                'url': 'https://example.com/2',
                'status_code': 200,
                'content_length': 3000,
                'response_time': 0.3,
                'data': {'links': ['link4', 'link5']}
            },
            {
                'url': 'https://example.com/3',
                'status_code': 500,
                'error': 'Server error'
            }
        ]
        
        analysis = self.scraper.analyze_scraped_data(mock_data)
        
        assert isinstance(analysis, dict)
        assert 'total_pages' in analysis
        assert 'total_content_length' in analysis
        assert 'total_links_found' in analysis
        assert 'average_response_time' in analysis
        assert 'status_code_distribution' in analysis
        assert 'successful_requests' in analysis
        assert 'failed_requests' in analysis
        
        assert analysis['total_pages'] == 3
        assert analysis['total_content_length'] == 8000
        assert analysis['total_links_found'] == 5
        assert analysis['successful_requests'] == 2
        assert analysis['failed_requests'] == 1
    
    @pytest.mark.slow
    def test_large_scale_scraping(self):
        """Test scraping many URLs."""
        urls = [f"https://example.com/page{i}" for i in range(20)]
        
        start_time = time.time()
        results = self.scraper.scrape_urls(urls)
        end_time = time.time()
        
        assert len(results) == 20
        assert end_time - start_time > 0.1  # Should take some time
        
        # Analyze the results
        analysis = self.scraper.analyze_scraped_data(results)
        assert analysis['total_pages'] == 20


class TestNetworkTester:
    """Test cases for NetworkTester class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.tester = NetworkTester()
    
    def test_initialization(self):
        """Test tester initialization."""
        assert self.tester.test_results == []
    
    def test_ping_test(self):
        """Test ping functionality."""
        hosts = ['example.com', 'google.com']
        results = self.tester.ping_test(hosts, count=3)
        
        assert isinstance(results, dict)
        assert len(results) == len(hosts)
        
        for host in hosts:
            assert host in results
            ping_result = results[host]
            
            assert 'packets_sent' in ping_result
            assert 'packets_received' in ping_result
            assert 'packet_loss_percent' in ping_result
            assert 'avg_ping_ms' in ping_result
            assert 'min_ping_ms' in ping_result
            assert 'max_ping_ms' in ping_result
            assert 'ping_times' in ping_result
            
            assert ping_result['packets_sent'] == 3
            assert 0 <= ping_result['packet_loss_percent'] <= 100
            assert ping_result['avg_ping_ms'] >= 0
    
    def test_bandwidth_test(self):
        """Test bandwidth testing."""
        results = self.tester.bandwidth_test(test_duration=3)  # Short for tests
        
        assert isinstance(results, dict)
        assert 'avg_download_mbps' in results
        assert 'avg_upload_mbps' in results
        assert 'max_download_mbps' in results
        assert 'max_upload_mbps' in results
        assert 'min_download_mbps' in results
        assert 'min_upload_mbps' in results
        
        # Check reasonable ranges
        assert results['avg_download_mbps'] > 0
        assert results['avg_upload_mbps'] > 0
        assert results['max_download_mbps'] >= results['avg_download_mbps']
        assert results['max_upload_mbps'] >= results['avg_upload_mbps']
    
    @pytest.mark.slow
    def test_comprehensive_network_test(self):
        """Test comprehensive network testing."""
        hosts = ['example.com', 'github.com', 'python.org']
        
        # Run ping tests
        ping_results = self.tester.ping_test(hosts, count=2)
        assert len(ping_results) == 3
        
        # Run bandwidth test
        bandwidth_results = self.tester.bandwidth_test(test_duration=5)
        assert 'avg_download_mbps' in bandwidth_results


class TestNetworkOperations:
    """Test the complete network operations pipeline."""
    
    def test_run_network_operations(self):
        """Test the complete network operations pipeline."""
        results = run_network_operations()
        
        assert isinstance(results, dict)
        assert 'scraping_analysis' in results
        assert 'ping_results' in results
        assert 'bandwidth_results' in results
        assert 'total_operations' in results
        
        # Check scraping analysis
        scraping_analysis = results['scraping_analysis']
        assert 'total_pages' in scraping_analysis
        assert 'total_content_length' in scraping_analysis
        
        # Check ping results
        ping_results = results['ping_results']
        assert isinstance(ping_results, dict)
        assert len(ping_results) > 0
        
        # Check bandwidth results
        bandwidth_results = results['bandwidth_results']
        assert 'avg_download_mbps' in bandwidth_results
        assert 'avg_upload_mbps' in bandwidth_results
    
    @pytest.mark.slow
    def test_performance_monitoring(self):
        """Test performance monitoring of network operations."""
        start_time = time.time()
        
        results = run_network_operations()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Should take a reasonable amount of time
        assert execution_time > 5  # At least 5 seconds
        assert execution_time < 300  # Less than 5 minutes
        
        print(f"Network operations completed in {execution_time:.2f} seconds")
        
        # Check that we got meaningful results
        assert results['total_operations'] > 20


class TestIntegration:
    """Integration tests for network utilities."""
    
    def test_scraper_and_tester_integration(self):
        """Test using scraper and tester together."""
        scraper = WebScraper(delay_range=(0.01, 0.03))
        tester = NetworkTester()
        
        # Scrape some URLs
        urls = [f"https://test.com/page{i}" for i in range(5)]
        scraped_results = scraper.scrape_urls(urls)
        
        # Analyze scraped data
        analysis = scraper.analyze_scraped_data(scraped_results)
        
        # Run network tests
        ping_results = tester.ping_test(['test.com'], count=2)
        
        # Combine results
        combined_results = {
            'scraping': analysis,
            'network': ping_results
        }
        
        assert 'scraping' in combined_results
        assert 'network' in combined_results
        assert combined_results['scraping']['total_pages'] == 5


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "-s"])