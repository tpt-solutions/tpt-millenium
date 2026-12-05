#!/usr/bin/env python3
"""
Memory Optimization Utilities for TPT Millennium
Provides memory-efficient data structures and algorithms for large computations.
"""

import gc
import os
import threading
import time
from collections import deque
from typing import Any, Dict, Generator, List, Optional

import numpy as np
import psutil


class MemoryMonitor:
    """Monitor system memory usage and provide optimization recommendations."""

    def __init__(self, warning_threshold: float = 0.8, critical_threshold: float = 0.9):
        """
        Initialize memory monitor.

        Args:
            warning_threshold (float): Memory usage percentage to trigger warnings (0.0-1.0)
            critical_threshold (float): Memory usage percentage to trigger critical actions (0.0-1.0)
        """
        self.warning_threshold = warning_threshold
        self.critical_threshold = critical_threshold
        self.process = psutil.Process(os.getpid())
        self.memory_history = deque(maxlen=100)  # Keep last 100 measurements

    def get_memory_usage(self) -> Dict[str, float]:
        """Get current memory usage statistics."""
        memory_info = self.process.memory_info()
        memory_percent = self.process.memory_percent()

        # Convert bytes to MB
        rss_mb = memory_info.rss / (1024 * 1024)
        vms_mb = memory_info.vms / (1024 * 1024)

        system_memory = psutil.virtual_memory()
        system_used_mb = system_memory.used / (1024 * 1024)
        system_total_mb = system_memory.total / (1024 * 1024)

        stats = {
            "process_rss_mb": rss_mb,
            "process_vms_mb": vms_mb,
            "process_percent": memory_percent,
            "system_used_mb": system_used_mb,
            "system_total_mb": system_total_mb,
            "system_percent": system_memory.percent / 100.0,
        }

        # Store in history
        self.memory_history.append(stats)

        return stats

    def should_trigger_warning(self) -> bool:
        """Check if memory usage should trigger a warning."""
        current = self.get_memory_usage()
        return current["process_percent"] / 100.0 >= self.warning_threshold

    def should_trigger_critical(self) -> bool:
        """Check if memory usage should trigger critical actions."""
        current = self.get_memory_usage()
        return current["process_percent"] / 100.0 >= self.critical_threshold

    def get_memory_recommendations(self) -> List[str]:
        """Get memory optimization recommendations based on current usage."""
        current = self.get_memory_usage()
        recommendations = []

        if current["process_percent"] / 100.0 > self.critical_threshold:
            recommendations.extend(
                [
                    "CRITICAL: Memory usage is very high!",
                    "Consider reducing lattice sizes or computation parameters",
                    "Try processing data in smaller batches",
                    "Consider using memory-mapped files for large datasets",
                ]
            )
        elif current["process_percent"] / 100.0 > self.warning_threshold:
            recommendations.extend(
                [
                    "WARNING: Memory usage is high",
                    "Consider optimizing data structures",
                    "Try using generators for large computations",
                    "Consider clearing unused variables and calling gc.collect()",
                ]
            )

        # Check for memory growth trend
        if len(self.memory_history) >= 10:
            recent = list(self.memory_history)[-10:]
            growth_trend = np.polyfit(
                range(len(recent)), [m["process_rss_mb"] for m in recent], 1
            )[0]

            if growth_trend > 100:  # Growing more than 100MB per measurement
                recommendations.append(
                    "WARNING: Memory usage is growing rapidly - possible memory leak"
                )

        return recommendations


class MemoryEfficientArray:
    """Memory-efficient array with automatic cleanup and chunking."""

    def __init__(self, dtype=np.float64, chunk_size: int = 1000000):
        """
        Initialize memory-efficient array.

        Args:
            dtype: NumPy data type for the array
            chunk_size (int): Size of each memory chunk
        """
        self.dtype = dtype
        self.chunk_size = chunk_size
        self.chunks = []
        self.total_size = 0
        self._lock = threading.Lock()

    def append(self, value):
        """Append a value to the array."""
        with self._lock:
            if not self.chunks or len(self.chunks[-1]) >= self.chunk_size:
                self.chunks.append(np.empty(self.chunk_size, dtype=self.dtype))
                self.chunks[-1] = np.resize(self.chunks[-1], 0)  # Start empty

            self.chunks[-1] = np.append(self.chunks[-1], value)
            self.total_size += 1

    def extend(self, values):
        """Extend array with multiple values."""
        for value in values:
            self.append(value)

    def __getitem__(self, index):
        """Get item at index."""
        if index < 0:
            index = self.total_size + index

        if index >= self.total_size or index < 0:
            raise IndexError("Index out of range")

        chunk_idx = 0
        while index >= len(self.chunks[chunk_idx]):
            index -= len(self.chunks[chunk_idx])
            chunk_idx += 1

        return self.chunks[chunk_idx][index]

    def __len__(self):
        """Get total length."""
        return self.total_size

    def to_numpy(self) -> np.ndarray:
        """Convert to contiguous numpy array."""
        if not self.chunks:
            return np.array([], dtype=self.dtype)

        # Concatenate all chunks
        result = np.concatenate(self.chunks)
        return result

    def clear(self):
        """Clear all data and free memory."""
        self.chunks.clear()
        self.total_size = 0
        gc.collect()


class StreamingProcessor:
    """Process large datasets in streaming fashion to minimize memory usage."""

    def __init__(self, batch_size: int = 1000, max_memory_mb: float = 500):
        """
        Initialize streaming processor.

        Args:
            batch_size (int): Number of items to process in each batch
            max_memory_mb (float): Maximum memory to use before triggering cleanup
        """
        self.batch_size = batch_size
        self.max_memory_mb = max_memory_mb
        self.memory_monitor = MemoryMonitor()

    def process_in_batches(
        self, data_generator: Generator, processor_func
    ) -> Generator:
        """
        Process data in batches to control memory usage.

        Args:
            data_generator: Generator yielding data items
            processor_func: Function to process each batch

        Yields:
            Processed results
        """
        batch = []

        for item in data_generator:
            batch.append(item)

            if len(batch) >= self.batch_size:
                # Check memory usage
                memory_stats = self.memory_monitor.get_memory_usage()
                if memory_stats["process_rss_mb"] > self.max_memory_mb:
                    gc.collect()  # Force garbage collection

                # Process batch
                result = processor_func(batch)
                yield result
                batch.clear()

        # Process remaining items
        if batch:
            result = processor_func(batch)
            yield result


class ComputationCache:
    """LRU cache for computation results to avoid redundant calculations."""

    def __init__(self, max_size: int = 1000):
        """
        Initialize computation cache.

        Args:
            max_size (int): Maximum number of cached results
        """
        self.max_size = max_size
        self.cache = {}
        self.access_order = deque()
        self._lock = threading.Lock()

    def get(self, key) -> Optional[Any]:
        """Get cached result for key."""
        with self._lock:
            if key in self.cache:
                # Move to end (most recently used)
                self.access_order.remove(key)
                self.access_order.append(key)
                return self.cache[key]
            return None

    def put(self, key, value):
        """Store result in cache."""
        with self._lock:
            if key in self.cache:
                # Update existing
                self.access_order.remove(key)
            elif len(self.cache) >= self.max_size:
                # Remove least recently used
                lru_key = self.access_order.popleft()
                del self.cache[lru_key]

            self.cache[key] = value
            self.access_order.append(key)

    def clear(self):
        """Clear all cached results."""
        with self._lock:
            self.cache.clear()
            self.access_order.clear()


class OptimizedLattice:
    """Memory-optimized lattice for gauge theory simulations."""

    def __init__(self, size: int, use_memory_mapping: bool = False):
        """
        Initialize optimized lattice.

        Args:
            size (int): Lattice size (N x N)
            use_memory_mapping (bool): Whether to use memory-mapped files
        """
        self.size = size
        self.use_memory_mapping = use_memory_mapping

        if use_memory_mapping:
            # Use memory-mapped numpy arrays for very large lattices
            self._init_memory_mapped()
        else:
            # Use regular numpy arrays with chunking
            self._init_chunked()

    def _init_memory_mapped(self):
        """Initialize memory-mapped lattice for very large sizes."""
        import mmap
        import tempfile

        # Create temporary file for memory mapping
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.close()

        # Calculate array size: size*size*2*3 floats (x,y,mu,color)
        array_size = self.size * self.size * 2 * 3
        array_bytes = array_size * 8  # 8 bytes per float64

        # Pre-allocate file
        with open(temp_file.name, "wb") as f:
            f.write(b"\x00" * array_bytes)

        # Memory map the file
        self.mapped_file = open(temp_file.name, "r+b")
        self.lattice = np.memmap(
            self.mapped_file,
            dtype=np.float64,
            mode="r+",
            shape=(self.size, self.size, 2, 3),
        )
        self.temp_filename = temp_file.name

    def _init_chunked(self):
        """Initialize chunked lattice for normal sizes."""
        # Use memory-efficient storage
        self.lattice = np.zeros(
            (self.size, self.size, 2, 3), dtype=np.float32
        )  # Use float32 to save memory

    def __getitem__(self, key):
        """Get lattice value."""
        return self.lattice[key]

    def __setitem__(self, key, value):
        """Set lattice value."""
        self.lattice[key] = value

    def randomize(self):
        """Randomize lattice values."""
        self.lattice = np.random.uniform(-1, 1, self.lattice.shape).astype(
            self.lattice.dtype
        )

    def cleanup(self):
        """Clean up resources."""
        if self.use_memory_mapping:
            self.mapped_file.close()
            os.unlink(self.temp_filename)


# Global instances
_memory_monitor = None
_computation_cache = None


def get_memory_monitor():
    """Get global memory monitor instance."""
    global _memory_monitor
    if _memory_monitor is None:
        _memory_monitor = MemoryMonitor()
    return _memory_monitor


def get_computation_cache():
    """Get global computation cache instance."""
    global _computation_cache
    if _computation_cache is None:
        _computation_cache = ComputationCache()
    return _computation_cache


# Utility functions for memory optimization
def force_garbage_collection():
    """Force garbage collection and return memory stats."""
    before = get_memory_monitor().get_memory_usage()
    gc.collect()
    after = get_memory_monitor().get_memory_usage()

    return {
        "freed_mb": before["process_rss_mb"] - after["process_rss_mb"],
        "before_mb": before["process_rss_mb"],
        "after_mb": after["process_rss_mb"],
    }


def optimize_numpy_arrays():
    """Apply numpy memory optimizations."""
    # Disable numpy's memory pool for more predictable memory usage
    # This can help with memory fragmentation issues
    os.environ["NUMPY_MADVISE_HUGEPAGE"] = "0"


def get_memory_optimization_tips() -> List[str]:
    """Get general memory optimization tips."""
    return [
        "Use float32 instead of float64 where precision allows",
        "Process data in batches rather than loading everything at once",
        "Use generators for large data processing",
        "Clear unused variables explicitly",
        "Call gc.collect() periodically during long computations",
        "Use memory-mapped files for very large datasets",
        "Consider using sparse data structures for sparse data",
        "Profile memory usage regularly during development",
    ]


if __name__ == "__main__":
    # Test memory optimization utilities
    print("Memory Optimization Test")
    print("=" * 40)

    # Test memory monitor
    monitor = get_memory_monitor()
    stats = monitor.get_memory_usage()
    print(f"Current memory usage: {stats['process_rss_mb']:.1f} MB")

    # Test memory-efficient array
    print("\nTesting MemoryEfficientArray...")
    array = MemoryEfficientArray()
    for i in range(10000):
        array.append(float(i))

    print(f"Array length: {len(array)}")
    print(f"First element: {array[0]}")
    print(f"Last element: {array[-1]}")

    # Test garbage collection
    print("\nTesting garbage collection...")
    gc_stats = force_garbage_collection()
    print(f"Garbage collection freed: {gc_stats['freed_mb']:.1f} MB")

    # Test computation cache
    print("\nTesting computation cache...")
    cache = get_computation_cache()
    cache.put("test_key", "test_value")
    retrieved = cache.get("test_key")
    print(f"Cache retrieval: {retrieved}")

    print("\nMemory optimization test completed!")
