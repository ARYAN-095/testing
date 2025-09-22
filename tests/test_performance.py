"""
Performance and stress tests.
"""
import pytest
import time
import sys
import os
import concurrent.futures
import threading

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from pro_actions.data_processor import DataProcessor
    from pro_actions.ml_utils import SimpleMLModel, run_ml_pipeline
    from pro_actions.network_utils import WebScraper, run_network_operations
except ImportError:
    # Fallback for testing without dependencies
    DataProcessor = None
    SimpleMLModel = None
    WebScraper = None


class TestPerformance:
    """Performance and stress tests."""
    
    @pytest.mark.slow
    def test_concurrent_data_processing(self):
        """Test concurrent data processing operations."""
        if DataProcessor is None:
            pytest.skip("DataProcessor not available")
        
        def process_data(processor_id):
            processor = DataProcessor(data_size=1000)
            data = processor.generate_synthetic_data()
            stats = processor.complex_statistical_analysis(data)
            return f"Processor {processor_id} completed"
        
        start_time = time.time()
        
        # Run multiple processors concurrently
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            futures = [executor.submit(process_data, i) for i in range(3)]
            results = [future.result() for future in concurrent.futures.as_completed(futures)]
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert len(results) == 3
        assert execution_time > 3  # Should take some time
        print(f"Concurrent processing completed in {execution_time:.2f} seconds")
    
    @pytest.mark.slow
    def test_memory_intensive_operations(self):
        """Test memory-intensive operations."""
        if DataProcessor is None:
            pytest.skip("DataProcessor not available")
        
        processor = DataProcessor(data_size=10000)  # Larger dataset
        
        start_time = time.time()
        
        # Generate large dataset
        data = processor.generate_synthetic_data()
        
        # Run multiple matrix operations
        for i in range(3):
            matrix_result = processor.matrix_operations(size=200)
            print(f"Matrix operation {i+1}/3 completed")
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert data is not None
        assert execution_time > 2
        print(f"Memory intensive operations completed in {execution_time:.2f} seconds")
    
    @pytest.mark.slow
    def test_cpu_intensive_calculations(self):
        """Test CPU-intensive calculations."""
        if DataProcessor is None:
            pytest.skip("DataProcessor not available")
        
        processor = DataProcessor()
        
        start_time = time.time()
        
        # Run multiple CPU-intensive operations
        operations = [
            lambda: processor.monte_carlo_simulation(50000),
            lambda: processor.fibonacci_calculation(35),
            lambda: processor.monte_carlo_simulation(30000),
        ]
        
        results = []
        for i, operation in enumerate(operations):
            print(f"Running CPU operation {i+1}/{len(operations)}...")
            result = operation()
            results.append(result)
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert len(results) == 3
        assert execution_time > 5  # Should take significant time
        print(f"CPU intensive calculations completed in {execution_time:.2f} seconds")
    
    @pytest.mark.slow
    def test_ml_training_stress(self):
        """Test ML training under stress conditions."""
        if SimpleMLModel is None:
            pytest.skip("SimpleMLModel not available")
        
        def train_model(model_id, epochs):
            model = SimpleMLModel(learning_rate=0.01, epochs=epochs)
            X, y = model.generate_training_data(2000)
            results = model.train(X, y)
            return f"Model {model_id} trained with accuracy: {results['accuracy']:.3f}"
        
        start_time = time.time()
        
        # Train multiple models with different configurations
        training_configs = [
            (1, 300),
            (2, 400),
            (3, 250),
        ]
        
        results = []
        for model_id, epochs in training_configs:
            print(f"Training model {model_id} for {epochs} epochs...")
            result = train_model(model_id, epochs)
            results.append(result)
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert len(results) == 3
        assert execution_time > 10  # Should take significant time
        print(f"ML training stress test completed in {execution_time:.2f} seconds")
    
    @pytest.mark.slow
    def test_network_operations_stress(self):
        """Test network operations under stress."""
        if WebScraper is None:
            pytest.skip("WebScraper not available")
        
        start_time = time.time()
        
        # Run network operations multiple times
        for iteration in range(2):
            print(f"Running network operations iteration {iteration + 1}/2...")
            results = run_network_operations()
            assert 'scraping_analysis' in results
            assert 'ping_results' in results
            assert 'bandwidth_results' in results
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert execution_time > 10  # Should take significant time
        print(f"Network stress test completed in {execution_time:.2f} seconds")
    
    @pytest.mark.slow
    def test_comprehensive_pipeline(self):
        """Test comprehensive pipeline combining all operations."""
        start_time = time.time()
        
        results = {}
        
        # Data processing phase
        if DataProcessor is not None:
            print("Running data processing phase...")
            processor = DataProcessor(data_size=2000)
            data_results = processor.process_all()
            results['data_processing'] = data_results
        
        # ML training phase
        if SimpleMLModel is not None:
            print("Running ML training phase...")
            ml_results = run_ml_pipeline()
            results['ml_training'] = ml_results
        
        # Network operations phase
        if WebScraper is not None:
            print("Running network operations phase...")
            network_results = run_network_operations()
            results['network_operations'] = network_results
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Should have run for a significant amount of time
        assert execution_time > 15  # At least 15 seconds
        print(f"Comprehensive pipeline completed in {execution_time:.2f} seconds")
        
        # Verify we got results from all available phases
        if DataProcessor is not None:
            assert 'data_processing' in results
        if SimpleMLModel is not None:
            assert 'ml_training' in results
        if WebScraper is not None:
            assert 'network_operations' in results


class TestStressScenarios:
    """Stress test scenarios."""
    
    @pytest.mark.slow
    def test_repeated_operations(self):
        """Test repeated operations over time."""
        if DataProcessor is None:
            pytest.skip("DataProcessor not available")
        
        start_time = time.time()
        
        # Repeat operations multiple times
        for iteration in range(5):
            print(f"Stress iteration {iteration + 1}/5...")
            
            processor = DataProcessor(data_size=500)
            data = processor.generate_synthetic_data()
            stats = processor.complex_statistical_analysis(data)
            pi_estimate = processor.monte_carlo_simulation(5000)
            
            # Verify results are reasonable
            assert data is not None
            assert stats is not None
            assert 2.5 < pi_estimate < 4.0
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert execution_time > 8  # Should take time
        print(f"Stress test completed in {execution_time:.2f} seconds")
    
    @pytest.mark.slow
    def test_threading_stress(self):
        """Test operations under threading stress."""
        if DataProcessor is None:
            pytest.skip("DataProcessor not available")
        
        results = []
        threads = []
        
        def worker(worker_id):
            processor = DataProcessor(data_size=300)
            data = processor.generate_synthetic_data()
            matrix_result = processor.matrix_operations(100)
            results.append(f"Worker {worker_id} completed")
        
        start_time = time.time()
        
        # Create and start multiple threads
        for i in range(4):
            thread = threading.Thread(target=worker, args=(i,))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert len(results) == 4
        assert execution_time > 3
        print(f"Threading stress test completed in {execution_time:.2f} seconds")


class TestEdgeCases:
    """Test edge cases and error conditions."""
    
    def test_empty_data_handling(self):
        """Test handling of empty data."""
        if DataProcessor is None:
            pytest.skip("DataProcessor not available")
        
        processor = DataProcessor(data_size=0)
        # This should handle gracefully or raise appropriate error
        try:
            data = processor.generate_synthetic_data()
            # If it succeeds, verify the result
            assert len(data) == 0
        except Exception as e:
            # If it fails, should be a reasonable error
            assert isinstance(e, (ValueError, RuntimeError))
    
    def test_extreme_parameters(self):
        """Test with extreme parameters."""
        if SimpleMLModel is None:
            pytest.skip("SimpleMLModel not available")
        
        # Test with very high learning rate
        model = SimpleMLModel(learning_rate=10.0, epochs=10)
        X, y = model.generate_training_data(50)
        
        # Should not crash, though may not converge well
        try:
            results = model.train(X, y)
            assert isinstance(results, dict)
        except Exception as e:
            # Should be a reasonable error
            assert isinstance(e, (ValueError, RuntimeError, OverflowError))


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "-s", "-m", "slow"])