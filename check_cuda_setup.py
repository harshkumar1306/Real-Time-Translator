import torch
import os
import ctypes
import glob
import platform

def check_cuda():
    print("========= CUDA & GPU Info =========")
    print(f"CUDA available: {torch.cuda.is_available()}")

    if torch.cuda.is_available():
        print(f"CUDA version (from torch): {torch.version.cuda}")
        print(f"cuDNN enabled: {torch.backends.cudnn.enabled}")
        print(f"cuDNN version: {torch.backends.cudnn.version()}")
        print(f"Device count: {torch.cuda.device_count()}")
        print(f"Current device: {torch.cuda.current_device()}")
        print(f"Device name: {torch.cuda.get_device_name(0)}")
    else:
        print("❌ CUDA is NOT available.")

def check_dlls():
    print("\n========= Checking for CUDA DLLs =========")
    cuda_path = os.environ.get("CUDA_PATH", "C:\\Program Files\\NVIDIA GPU Computing Toolkit\\CUDA\\v12.1")
    dlls = ["cublas64_*.dll", "cudart64_*.dll", "cudnn64_*.dll"]

    for pattern in dlls:
        files = glob.glob(os.path.join(cuda_path, "bin", pattern))
        if files:
            print(f"✅ Found {pattern}:")
            for f in files:
                print("   →", f)
        else:
            print(f"❌ Missing {pattern} in: {cuda_path}\\bin")

def check_env_paths():
    print("\n========= Environment Variables =========")
    path = os.environ.get("PATH", "")
    cuda_path = os.environ.get("CUDA_PATH", "Not Set")
    print(f"CUDA_PATH: {cuda_path}")
    print("PATH includes CUDA bin:", any("CUDA" in p and "bin" in p for p in path.split(";")))

def check_libnvvp():
    print("\n========= Checking libnvvp (Profiler GUI) =========")
    cuda_path = os.environ.get("CUDA_PATH", "C:\\Program Files\\NVIDIA GPU Computing Toolkit\\CUDA\\v12.1")
    libnvvp_path = os.path.join(cuda_path, "libnvvp")
    exists = os.path.isdir(libnvvp_path)
    print(f"libnvvp path: {libnvvp_path}")
    print("✅ Found libnvvp" if exists else "❌ libnvvp not found")

if __name__ == "__main__":
    check_cuda()
    check_dlls()
    check_env_paths()
    check_libnvvp()
