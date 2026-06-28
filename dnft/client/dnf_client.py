import subprocess
from dataclasses import dataclass

@dataclass
class Package:
    name: str
    version: str
    description: str

class DNFClient:
    def makecache(self) -> bool:
        """Run 'dnf makecache' to update the package cache."""
        result = subprocess.run(
            ['dnf', 'makecache'],
            capture_output=True,
            text=True)
        return result.returncode == 0
    
    def search(self, query: str) -> list[Package]:
        """Search packages. Returns list of Package objects."""
        result = subprocess.run(
            ["dnf", "search", query, "--quiet"],
            capture_output=True,
            text=True
        )
        packages = []
        for line in result.stdout.splitlines():
            # dnf search output: "name.arch : summary"
            if " : " in line:
                left, summary = line.split(" : ", 1)
                name = left.split(".")[0].strip()
                packages.append(Package(
                    name=name,
                    version="",
                    summary=summary.strip()
                ))
        return packages
    
    def install(self, package: str, password: str | None = None):
        """
        Install a package. Suspends TUI so sudo can use the real TTY.
        Call this only after app.suspend() in the screen.
        """
        subprocess.run(["sudo", "dnf", "install", "-y", package])