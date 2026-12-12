from setuptools import setup, find_packages
from pathlib import Path

ROOT = Path(__file__).parent

readme = ROOT / "README.md"

setup(
    name="aiowbchat",
    version="0.1.0",
    author="aiowbchat",
    description="Async Python library for WB Chat API",

    long_description=(
        readme.read_text(encoding="utf-8")
        if readme.exists()
        else "Async Python library for WB Chat API"
    ),

    long_description_content_type="text/markdown",

    packages=find_packages(),

    include_package_data=True,

    install_requires=[
        "aiohttp>=3.9.0",
    ],

    python_requires=">=3.9",

    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],

    keywords=[
        "aiowbchat",
        "wildberries",
        "chat",
        "async",
        "api",
    ],
) 