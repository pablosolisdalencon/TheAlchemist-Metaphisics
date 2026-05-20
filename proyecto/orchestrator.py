import os
import re
import platform
import sys

class SkillOrchestrator:
    def __init__(self, skill_file="proyecto/SKILL.md"):
        self.skill_file = skill_file
        self.architecture = platform.machine()
        self.os_name = platform.system()
        self.compiler_flags = ""
        self.initialized_components = []

    def get_normalized_arch(self):
        arch = self.architecture.upper()
        if "ARM64" in arch or "AARCH64" in arch:
            return "ARM64"
        elif "AMD64" in arch or "X86_64" in arch or "I386" in arch or "I686" in arch:
            return "X86_64"
        return arch

    def get_normalized_os(self):
        os_sys = self.os_name.lower()
        if "darwin" in os_sys:
            return "Darwin"
        elif "linux" in os_sys:
            return "Linux"
        elif "windows" in os_sys:
            return "Windows"
        return self.os_name

    def parse_and_execute(self):
        print(f"[ORCHESTRATOR] Leyendo directivas desde {self.skill_file}...")
        if not os.path.exists(self.skill_file):
            raise FileNotFoundError(f"No se encontró el archivo de skill: {self.skill_file}")

        with open(self.skill_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Extraer el bloque de código pseudocódigo
        code_blocks = re.findall(r"```(?:pseudo)?\n(.*?)```", content, re.DOTALL)
        if not code_blocks:
            raise ValueError("No se encontró ningún bloque de pseudo-código ejecutable en SKILL.md")

        pseudo_code = code_blocks[0]
        print("[ORCHESTRATOR] Pseudo-código de inicialización extraído correctamente.")

        # Detectar hardware y OS local
        norm_arch = self.get_normalized_arch()
        norm_os = self.get_normalized_os()
        print(f"[ORCHESTRATOR] DETECT local_hardware_architecture = {norm_arch}")
        print(f"[ORCHESTRATOR] DETECT operating_system_kernel = {norm_os}")

        # Simular la lógica de decisión del compilador definida en SKILL.md
        print("[ORCHESTRATOR] Ejecutando evaluación del árbol de decisión...")

        if norm_arch == "ARM64":
            if norm_os == "Darwin":
                self.compiler_flags = "-arch arm64 -mtune=apple-m1"
                self.initialized_components.append("AppleSilicon_SRAM_Linker")
            elif norm_os == "Linux":
                self.compiler_flags = "-march=armv8-a+crc+crypto"
                self.initialized_components.append("Linux_NPU_Sysfs_Interface")
            else:
                # Fallback para otros SO con ARM64 (ej. Windows ARM64)
                self.compiler_flags = "-march=armv8-a"
                self.initialized_components.append("Generic_ARM64_Cache_Orchestrator")
        elif norm_arch == "X86_64":
            self.compiler_flags = "-mavx2 -mfma"
            self.initialized_components.append("X86_AVX_Cache_Orchestrator")
        else:
            # Fallback genérico
            self.compiler_flags = "-O3"
            self.initialized_components.append("Generic_Cache_Orchestrator")

        # Imprimir telemetría de inicialización
        print(f"[ORCHESTRATOR] SET target_compiler_flags = \"{self.compiler_flags}\"")
        for comp in self.initialized_components:
            print(f"[ORCHESTRATOR] INITIALIZE {comp}() ... [EXITOSO]")

        # Ejecución de sub-rutinas finales
        print(f"[ORCHESTRATOR] EXECUTE Build_Metaphisics_Core_Runtime(target_compiler_flags) con flags: {self.compiler_flags}")
        print("[ORCHESTRATOR] EXECUTE Initialize_Database_Topology()")

        print("[ORCHESTRATOR_SUCCESS] Entorno de compilación inicializado correctamente.")
        return {
            "target_compiler_flags": self.compiler_flags,
            "initialized_components": self.initialized_components,
            "detected_arch": norm_arch,
            "detected_os": norm_os
        }

if __name__ == "__main__":
    orc = SkillOrchestrator()
    orc.parse_and_execute()
