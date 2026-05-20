import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_path="proyecto/metaphisics_telemetry.db"):
        self.db_path = db_path

    def get_connection(self):
        # Enable foreign keys support in SQLite
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def run_migrations(self):
        print("[DATABASE] Iniciando ejecución de migraciones en orden jerárquico...")
        conn = self.get_connection()
        cursor = conn.cursor()

        try:
            # Paso 1: Plataformas Host (Sin dependencias)
            print("[DATABASE] Creando tabla 'plataformas_host'...")
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS plataformas_host (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE NOT NULL,
                kernel TEXT NOT NULL,
                version TEXT
            );
            """)

            # Paso 2: Topología de Silicio (Depende de Plataformas Host)
            print("[DATABASE] Creando tabla 'topologia_silicio'...")
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS topologia_silicio (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                plataforma_host_id INTEGER NOT NULL,
                chip_nombre TEXT UNIQUE NOT NULL,
                fabricante TEXT NOT NULL,
                arquitectura TEXT NOT NULL,
                FOREIGN KEY (plataforma_host_id) REFERENCES plataformas_host(id) ON DELETE CASCADE
            );
            """)

            # Paso 3: Bloques de Memoria y Cachés (Depende de Topología de Silicio)
            print("[DATABASE] Creando tabla 'bloques_memoria_caches'...")
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS bloques_memoria_caches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topologia_silicio_id INTEGER NOT NULL,
                cache_l1_latency_ns REAL,
                cache_l2_latency_ns REAL,
                cache_l3_latency_ns REAL,
                lpddr_bandwidth_gbps REAL,
                sram_size_mb REAL,
                FOREIGN KEY (topologia_silicio_id) REFERENCES topologia_silicio(id) ON DELETE CASCADE
            );
            """)

            # Paso 4: Registro Histórico de Estrés Térmico (Depende de Bloques de Memoria y Silicio)
            print("[DATABASE] Creando tabla 'registro_historico_estres_termico'...")
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS registro_historico_estres_termico (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topologia_silicio_id INTEGER NOT NULL,
                bloque_memoria_id INTEGER NOT NULL,
                joules_per_token REAL,
                thermal_log_json TEXT,
                entropy_history_json TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (topologia_silicio_id) REFERENCES topologia_silicio(id) ON DELETE CASCADE,
                FOREIGN KEY (bloque_memoria_id) REFERENCES bloques_memoria_caches(id) ON DELETE CASCADE
            );
            """)

            conn.commit()
            print("[DATABASE_SUCCESS] Migraciones completadas con éxito.")
        except Exception as e:
            conn.rollback()
            print(f"[DATABASE_ERROR] Error durante la migración: {e}")
            raise e
        finally:
            conn.close()

    def run_seeders(self):
        print("[DATABASE] Ejecutando seeders de datos iniciales...")
        conn = self.get_connection()
        cursor = conn.cursor()

        try:
            # Seed plataformas_host
            plataformas = [
                ("Darwin", "Darwin", "macOS Sonoma"),
                ("Linux_Ubuntu", "Linux", "Ubuntu 24.04 LTS"),
                ("Android_Kernel", "Linux", "Android 14 API 34"),
                ("Windows_NT", "Windows", "Windows 11")
            ]
            for nombre, kernel, version in plataformas:
                cursor.execute("""
                INSERT OR IGNORE INTO plataformas_host (nombre, kernel, version)
                VALUES (?, ?, ?)
                """, (nombre, kernel, version))

            # Fetch IDs to map silicon topology
            cursor.execute("SELECT id, nombre FROM plataformas_host")
            platform_map = {row[1]: row[0] for row in cursor.fetchall()}

            # Seed topologia_silicio
            silicio = [
                (platform_map["Darwin"], "Apple_M_Series", "Apple", "ARM64"),
                (platform_map["Android_Kernel"], "Snapdragon_NPU", "Qualcomm", "ARM64"),
                (platform_map["Windows_NT"], "Intel_Core_Ultra", "Intel", "X86_64"),
                (platform_map["Linux_Ubuntu"], "AMD_Ryzen_AI", "AMD", "X86_64")
            ]
            for plat_id, chip_nombre, fabricante, arquitectura in silicio:
                cursor.execute("""
                INSERT OR IGNORE INTO topologia_silicio (plataforma_host_id, chip_nombre, fabricante, arquitectura)
                VALUES (?, ?, ?, ?)
                """, (plat_id, chip_nombre, fabricante, arquitectura))

            conn.commit()
            print("[DATABASE_SUCCESS] Seeders completados con éxito.")
        except Exception as e:
            conn.rollback()
            print(f"[DATABASE_ERROR] Error durante la ejecución de seeders: {e}")
            raise e
        finally:
            conn.close()

if __name__ == "__main__":
    # Test script locally
    db = DatabaseManager()
    db.run_migrations()
    db.run_seeders()
