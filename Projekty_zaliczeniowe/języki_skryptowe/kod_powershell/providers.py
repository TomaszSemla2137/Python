from abc import ABC, abstractmethod
import json
import subprocess


class BaseSystemProvider(ABC):
    @abstractmethod
    def get_os_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_cpu_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_ram_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_motherboard_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_gpu_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_disks_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_network_info(self) -> dict | list:
        pass

    @abstractmethod
    def get_ip_config(self) -> dict | list:
        pass

    @abstractmethod
    def get_active_connections(self) -> dict | list:
        pass

    @abstractmethod
    def get_top_processes(self) -> dict | list:
        pass

    @abstractmethod
    def get_startup_programs(self) -> dict | list:
        pass


class WindowsProvider(BaseSystemProvider):
    def _run_ps(self, command: str) -> dict | list:
        full_cmd = f"[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; {command} | ConvertTo-Json -Compress"
        result = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", full_cmd],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True
        )
        return json.loads(result.stdout) if result.stdout.strip() else []

    def get_os_info(self) -> dict | list:
        return self._run_ps(
            "Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version, BuildNumber, OSArchitecture"
        )

    def get_cpu_info(self) -> dict | list:
        return self._run_ps(
            "Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed"
        )

    def get_ram_info(self) -> dict | list:
        return self._run_ps(
            "Get-CimInstance Win32_PhysicalMemory | Select-Object DeviceLocator, Capacity, Speed, Manufacturer, PartNumber"
        )

    def get_motherboard_info(self) -> dict | list:
        return self._run_ps(
            "Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer, Product, Version, SerialNumber"
        )

    def get_gpu_info(self) -> dict | list:
        return self._run_ps(
            "Get-CimInstance Win32_VideoController | Select-Object Name, AdapterRAM, DriverVersion, VideoModeDescription"
        )

    def get_disks_info(self) -> dict | list:
        return self._run_ps(
            "Get-PhysicalDisk | Select-Object FriendlyName, MediaType, Size, HealthStatus"
        )

    def get_network_info(self) -> dict | list:
        return self._run_ps(
            "Get-NetAdapter | Select-Object Name, InterfaceDescription, Status, MacAddress, LinkSpeed"
        )

    def get_ip_config(self) -> dict | list:
        return self._run_ps(
            "Get-NetIPConfiguration | Select-Object InterfaceAlias, "
            "@{Name='IPv4';Expression={($_.IPv4Address.IPAddress) -join ', '}}, "
            "@{Name='Gateway';Expression={($_.IPv4DefaultGateway.NextHop) -join ', '}}"
        )

    def get_active_connections(self) -> dict | list:
        return self._run_ps(
            "Get-NetTCPConnection -State Established, Listen | Select-Object LocalAddress, LocalPort, RemoteAddress, RemotePort, State, OwningProcess"
        )

    def get_top_processes(self) -> dict | list:
        return self._run_ps(
            "Get-Process | Sort-Object WorkingSet -Descending | Select-Object -First 15 Name, CPU, WorkingSet"
        )

    def get_startup_programs(self) -> dict | list:
        return self._run_ps(
            "Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location"
        )
