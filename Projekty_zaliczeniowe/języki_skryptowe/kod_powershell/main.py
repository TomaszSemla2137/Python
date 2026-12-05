#
from concurrent.futures import ThreadPoolExecutor, as_completed
#
import json
#
import subprocess
#
from providers import BaseSystemProvider, WindowsProvider
#
from report import ReportBuilder, ReportWriter

#
def collect_audit_data(provider: BaseSystemProvider) -> dict:
    tasks = {
        "sys": provider.get_os_info,
        "cpu": provider.get_cpu_info,
        "ram": provider.get_ram_info,
        "m_board": provider.get_motherboard_info,
        "video": provider.get_gpu_info,
        "disks": provider.get_disks_info,
        "network": provider.get_network_info,
        "ipconfig": provider.get_ip_config,
        "activ_con": provider.get_active_connections,
        "sys_monit": provider.get_top_processes,
        "startup": provider.get_startup_programs,
    }

    results = {}
    with ThreadPoolExecutor(max_workers=4) as executor:
        future_to_key = {executor.submit(func): key for key, func in tasks.items()}
        for future in as_completed(future_to_key):
            key = future_to_key[future]
            try:
                results[key] = future.result()
            except (subprocess.CalledProcessError, json.JSONDecodeError) as err:
                print(f"[BŁĄD] Sekcja '{key}': {err}")
                results[key] = []

    return results


def main() -> None:
    print("Zbieranie danych systemowych w wątkach...")
    provider = WindowsProvider()
    system_data = collect_audit_data(provider)

    builder = ReportBuilder(system_data)
    writer = ReportWriter(output_dir="./raporty")

    saved_path = writer.save(builder.build_full_markdown())
    print(f"Raport zapisany: {saved_path}")


if __name__ == "__main__":
    main()
