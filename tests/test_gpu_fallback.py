#!/usr/bin/env python3
"""
CPU fallback tests for utils/gpu_accelerator.py (13.4).

The GPU libraries (CuPy, PyCUDA, PyOpenCL, Numba) are blocked through
``sys.modules`` so the accelerator behaves as on a machine without them. The
CPU paths must then give the same results as plain NumPy. CI runs this file
explicitly on every platform so the fallback is always exercised.
"""

import os
import sys
import unittest
from unittest import mock

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BLOCKED_GPU_MODULES = {
    "cupy": None,
    "pycuda": None,
    "pycuda.driver": None,
    "pycuda.gpuarray": None,
    "pyopencl": None,
    "numba": None,
    "numba.cuda": None,
}


def _load_module():
    """Import (or reload) utils.gpu_accelerator with GPU libraries blocked."""
    with mock.patch.dict(sys.modules, BLOCKED_GPU_MODULES):
        sys.modules.pop("utils.gpu_accelerator", None)
        import utils.gpu_accelerator as module
    return module


class TestCpuFallback(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gpu = _load_module()
        with mock.patch.dict(sys.modules, BLOCKED_GPU_MODULES):
            cls.accelerator = cls.gpu.GPUAccelerator(backend="auto")

    def test_no_backend_selected_without_gpu_libraries(self):
        self.assertEqual(self.accelerator.available_backends, [])
        self.assertEqual(self.accelerator.current_backend, "cpu")
        self.assertFalse(self.accelerator.is_available())

    def test_device_info_reports_cpu(self):
        info = self.accelerator.get_device_info()
        self.assertEqual(info["backend"], "cpu")
        self.assertEqual(info["device_count"], 0)
        self.assertNotIn("devices", info)

    def test_transfers_are_identity_on_cpu(self):
        array = np.arange(6, dtype=float).reshape(2, 3)
        self.assertIs(self.accelerator.to_gpu(array), array)
        self.assertIs(self.accelerator.from_gpu(array), array)

    def test_complex_multiply_matches_numpy(self):
        maths = self.gpu.GPUMathematicalFunctions(self.accelerator)
        a = np.array([1 + 2j, 3 - 1j, 0.5j])
        b = np.array([2 - 1j, 1j, 4 + 0j])
        np.testing.assert_allclose(maths.complex_multiply(a, b), a * b)

    def test_matrix_multiply_matches_numpy(self):
        maths = self.gpu.GPUMathematicalFunctions(self.accelerator)
        a = np.arange(9, dtype=float).reshape(3, 3)
        b = np.eye(3) * 2.0
        np.testing.assert_allclose(maths.matrix_multiply(a, b), np.dot(a, b))

    def test_plaquettes_fallback_returns_one_value_per_site(self):
        lattice_sim = self.gpu.GPULatticeSimulation(self.accelerator)
        lattice = np.zeros((4, 4, 2, 3))
        plaquettes = lattice_sim.compute_plaquettes_gpu(lattice)
        self.assertEqual(np.shape(plaquettes), (16,))

    def test_explicit_gpu_request_falls_back_to_cpu(self):
        with mock.patch.dict(sys.modules, BLOCKED_GPU_MODULES):
            accelerator = self.gpu.GPUAccelerator(backend="cupy")
        self.assertFalse(accelerator.is_available())
        self.assertEqual(accelerator.current_backend, "cpu")

    def test_global_helpers_work_without_gpu(self):
        with mock.patch.dict(sys.modules, BLOCKED_GPU_MODULES):
            sys.modules.pop("utils.gpu_accelerator", None)
            import utils.gpu_accelerator as module

            self.assertFalse(module.get_gpu_accelerator().is_available())
            self.assertIsNotNone(module.get_gpu_math_functions())
            self.assertIsNotNone(module.get_gpu_lattice_simulation())
            self.assertEqual(
                module.benchmark_gpu_vs_cpu(np.dot, np.dot, np.eye(2), np.eye(2)),
                {"error": "GPU acceleration not available"},
            )


if __name__ == "__main__":
    unittest.main()
