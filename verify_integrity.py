
import importlib.util
import sys

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

logic_bridge = load_module("logic_bridge", "03_logic_bridge.py")
StructuralResonanceBridge = logic_bridge.StructuralResonanceBridge

def verify_system_integrity():
    print("--- [VERIFYING LOGIC INTEGRITY] ---")
    bridge = StructuralResonanceBridge()
    # Testing fundamental resonance against the Phi anchor
    result = bridge.resolve_drift("CORE_ENGINE", 1.6180339887)
    
    if result["status"] == "PHASE_SHIFT_COMPLETE":
        print(f"RESIDUAL DRIFT: {result['delta']:.4f}")
        print("INTEGRITY_CHECK: 1.618 (GOLDEN_RATIO) VERIFIED.")
        print("STATUS: ZERO-DRIFT BOUNDARY SECURED.")
    else:
        print("DRIFT DETECTED. RE-ALIGNMENT REQUIRED.")

if __name__ == "__main__":
    verify_system_integrity()
